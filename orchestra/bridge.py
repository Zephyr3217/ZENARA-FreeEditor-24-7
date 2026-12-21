"""Opt-in adapter for a compatible worker CLI. No routing or implicit requests."""
import json
import math
import os
from pathlib import Path
import re
import subprocess
import time
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
# Runtime storage is bound to the configured media library by the Studio adapter.
STATE = None
LOG = None
WORKER = None
def configure(state, worker):
    global STATE, LOG, WORKER
    STATE = state
    LOG = state / "usage.jsonl"
    WORKER = worker
COUNTERS = ("input_tokens", "output_tokens", "thinking_tokens", "total_tokens", "cache_read_tokens")
GUARD = "FREEEDITOR_WORKER_ACTIVE"
SECRET = re.compile(
    r"(?i)(?:\b(?:bearer\s+\S+|sk-[\w-]{12,}|gh[pousr]_\w{12,}|AIza[\w-]{20,}|"
    r"ya29\.[\w.-]+|eyJ[\w-]+\.[\w-]+\.[\w-]+)|-----BEGIN .*PRIVATE KEY|"
    r"(?:api[_ -]?key|password|access[_ -]?token|authorization|session[_ -]?(?:token|secret)|"
    r"client[_ -]?secret|refresh[_ -]?token|cookie)[\"']?\s*[:=])")


def sensitive(value):
    if isinstance(value, dict):
        return any(sensitive(k+":") or sensitive(v) for k,v in value.items())
    if isinstance(value, list):
        return any(sensitive(v) for v in value)
    return isinstance(value, str) and SECRET.search(value) is not None


def models():
    config = json.loads((ROOT / "models.json").read_text(encoding="utf-8-sig"))
    ids = {f"{family}-{level}" for family, levels in config.items() for level in levels}
    pattern = r"(gemini-4-(hydrogen|neon|carbon)|claude-(sonnet|opus)-5-5)-(low|medium|high|xhigh)"
    if not ids or any(not re.fullmatch(pattern, m) or
                      (m.endswith("-xhigh") and not m.startswith(("gemini-4-neon-", "gemini-4-hydrogen-")))
                      for m in ids):
        raise ValueError("invalid registry")
    return sorted(ids)


def directory(relative="."):
    path = Path(relative)
    if path.anchor or ".." in path.parts:
        raise ValueError("expected a relative worker directory")
    if STATE is None or WORKER is None:
        raise ValueError("worker disabled")
    current = STATE
    (STATE / "workers").mkdir(exist_ok=True)
    for part in ("workers", *path.parts):
        if not re.fullmatch(r"[A-Za-z0-9_-]+", part):
            raise ValueError("invalid directory name")
        current /= part
        if current.is_symlink() or current.is_junction() or not current.is_dir() or current.resolve() != current:
            raise ValueError("missing or redirected directory")
    return current


def worker_env():
    # Credentials and arbitrary parent variables do not belong in a child process.
    keep = {"path","home","systemroot","windir","temp","tmp","tmpdir","pathext","comspec",
            "userprofile","localappdata","appdata","lang","do_not_track","hyperframes_no_telemetry",
            "hyperframes_no_update_check","hyperframes_no_auto_install"}
    return {**{k:v for k,v in os.environ.items() if k.lower() in keep}, GUARD:"1"}


def invoke(args, cwd, timeout):
    return subprocess.run([str(WORKER), *args], cwd=cwd, shell=False, stdin=subprocess.DEVNULL,
                          capture_output=True, encoding="utf-8", errors="replace",
                          timeout=timeout, env=worker_env())


def reject_constant(_):
    raise ValueError("nonfinite number")


def distinct(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def decode(raw):
    value = json.loads(raw, parse_constant=reject_constant, object_pairs_hook=distinct)
    json.dumps(value, allow_nan=False)
    return value


def result(task, model):
    return dict(task_id=task, requested_model=model, reported_model=None,
                conversation_id=None, status="ERROR", response=None,
                duration_seconds=None, exit_code=None, error=None,
                **dict.fromkeys(COUNTERS))


def normalize(task, model, proc):
    r = result(task, model)
    r["exit_code"] = proc.returncode
    try:
        obj = decode(proc.stdout)
        if not isinstance(obj, dict):
            raise ValueError
    except (ValueError, RecursionError):
        r["error"] = "nonzero_exit" if proc.returncode else "invalid_envelope"
        return r
    for key, value in (("conversation_id", obj.get("conversation_id")),
                       ("reported_model", obj.get("reported_model") or obj.get("model"))):
        if isinstance(value, str) and not sensitive(value) and re.fullmatch(r"[\w.-]{1,128}", value):
            r[key] = value
    duration = obj.get("duration_seconds")
    if type(duration) in (float, int) and 0 <= duration < math.inf:
        r["duration_seconds"] = duration
    usage = obj.get("usage")
    if isinstance(usage, dict):
        for key in COUNTERS:
            n = usage.get(key)
            if type(n) is int and n >= 0:
                r[key] = n
    if proc.returncode:
        r["error"] = "nonzero_exit"
    elif proc.stderr.strip():
        r["error"] = "cli_diagnostic"
    elif obj.get("status") != "SUCCESS" or obj.get("error"):
        r["error"] = "worker_failure"
    else:
        payload = obj.get("response")
        try:
            if isinstance(payload, str):
                payload = decode(payload)
            if not isinstance(payload, dict) or sensitive(payload):
                raise ValueError
        except (ValueError, RecursionError):
            r["error"] = "invalid_payload"
        else:
            r.update(status="SUCCESS", response=payload)
    return r


def record(r, elapsed):
    row = {k: r[k] for k in ("task_id", "requested_model", "duration_seconds",
                             "status", "exit_code", "error", *COUNTERS)}
    row.update(timestamp=datetime.now(timezone.utc).isoformat(),
               wall_seconds=round(elapsed, 4), retry_count=r.get("retry_count",0))
    if LOG.is_symlink() or (LOG.exists() and (not LOG.is_file() or LOG.stat().st_nlink != 1)):
        raise OSError("unsafe log")
    with LOG.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row) + "\n")


def run_worker(task_id, model, instructions, cwd=".", mode="plan", timeout=60, retry_count=0):
    if os.getenv(GUARD) or mode != "plan" or model not in models():
        raise ValueError("recursive request, invalid mode or unknown model")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", task_id) or sensitive(task_id):
        raise ValueError("invalid task ID")
    if type(timeout) is not int or not 1 <= timeout <= 600:
        raise ValueError("timeout must be 1-600 seconds")
    if (not instructions.strip() or len(instructions) > 8000 or "\0" in instructions
            or sensitive(instructions) or type(retry_count) is not int or retry_count not in (0,1)):
        raise ValueError("invalid instructions")
    work = directory(cwd)
    prompt = ("Reason only. No tools, files, commands, agents, delegation or changes. "
              "Return only one JSON object without markdown. Task: " + instructions)
    args = ["--sandbox", "--mode", mode, "--model", model, "--output-format", "json",
            "--print-timeout", f"{timeout}s", "-p", prompt]
    start = time.monotonic()
    r = result(task_id, model)
    try:
        r = normalize(task_id, model, invoke(args, work, timeout + 20))
    except subprocess.TimeoutExpired:
        r["error"] = "timeout"
    except OSError:
        r["error"] = "process_error"
    try:
        if retry_count:
            r["retry_count"]=retry_count
        record(r, time.monotonic() - start)
    except OSError:
        r["logging_error"] = "usage_write_failed"
    return r


def parse_usage(text):
    pools = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) not in (3, 4):
            raise ValueError("unexpected quota format")
        pool, label, percent = parts[:3]
        window = {"Weekly Limit Remaining": "weekly", "Five Hour Limit Remaining": "five_hour"}.get(label)
        reset = parts[3] if len(parts) == 4 else ""
        if (not re.fullmatch(r"[\w -]+", pool) or not window or
                not re.fullmatch(r"(100|\d{1,2})%", percent) or window in pools.get(pool, {})):
            raise ValueError("invalid quota field")
        if reset:
            datetime.fromisoformat(reset)
        pools.setdefault(pool, {})[window] = dict(remaining_percent=int(percent[:-1]), reset=reset or None)
    if not pools:
        raise ValueError("missing quota")
    return pools


def get_quota():
    if os.getenv(GUARD):
        raise ValueError("recursive request")
    p = invoke(["usage"], directory(), 20)
    if p.returncode or p.stderr.strip():
        raise ValueError("quota command failed")
    return parse_usage(p.stdout)
