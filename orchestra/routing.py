"""Pure task classification and local operations. No external calls."""
import hashlib
import json
import re
import bridge

PROFILES = bridge.decode((bridge.ROOT/"profiles.json").read_text(encoding="utf-8-sig"))
LOCAL = {"parse", "sum", "sort", "validate", "metadata", "select", "unique", "count", "copy"}
HINTS = [
    ("review", r"code review|review|audit"),
    ("architecture", r"architect\w*|system design"),
    ("troubleshoot", r"debug|troubleshoot|diagnose|root cause"),
    ("refactor", "refactor"), ("implement", "implement|python|code"),
    ("script", "script|dialogue"), ("creative", "creative|storyboard|concept"),
    ("classify", r"classif\w*"), ("extract", "extract"), ("summarize", r"summari\w*"),
]
KEY = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,47}")


def require(ok):
    if not ok:
        raise ValueError("invalid task or policy")


def infer(text):
    for kind, pattern in HINTS:
        if re.search(r"\b(" + pattern + r")\b", text, re.I):
            return kind
    return "analysis"


def route(task):
    text = task.get("prompt", "")
    require(isinstance(text, str))
    if "kind" not in task and "data" in task and text.strip().lower() in LOCAL:
        kind = text.strip().lower()
        text = ""
    else:
        kind = task.get("kind") or infer(text)
    if "kind" not in task and kind=="analysis":
        # Ask the supervisor to encode deterministic requests as typed operations.
        require(not re.match(r"(?i)^\s*(calculate|compute|sort|count|sum|parse|validate|copy|rename|move|hash)\b",text))
    local = kind in LOCAL
    require(local or kind in PROFILES)
    risk = task.get("risk", "high" if kind in ("review","architecture") else "normal")
    complexity = task.get("complexity", "hard" if kind in ("architecture","complex") else "routine")
    require(risk in ("normal","high","critical") and complexity in ("routine","hard"))
    if not local and complexity == "hard" and kind == "analysis":
        kind = "complex"
    keys = task.get("keys", [])
    require(isinstance(keys, list) and len(keys)==len(set(keys)) and all(KEY.fullmatch(k) for k in keys))
    if local:
        require("model" not in task and not text)
        owner = "local"
    else:
        require(text.strip() and keys)
        owner = task.get("model", PROFILES[kind][0])
        require(owner in bridge.models())
        if risk == "critical" or re.search(r"\b(delete|deploy|publish|purchase|credentials)\b",text,re.I):
            owner = "codex"
    return dict(kind=kind, owner=owner, ai=not local, risk=risk, complexity=complexity,
                effort=owner.rsplit("-",1)[-1] if owner not in ("local","codex") else None,
                context=task.get("take",{}), format="json-object", required=keys,
                acceptance="Codex" if not local else "local checks")


def local(kind, data, keys):
    if kind == "parse":
        return {"value": bridge.decode(data)}
    if kind == "sum":
        require(isinstance(data,list) and all(type(n) in (int,float) for n in data))
        return {"value": sum(data)}
    if kind == "validate":
        require(isinstance(data,dict) and keys and all(k in data for k in keys))
        return {k:data[k] for k in keys}
    if kind == "select":
        require(isinstance(data,list) and keys)
        return {"value":[{k:row[k] for k in keys} for row in data]}
    if kind == "metadata":
        raw = json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
        return {"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    if kind == "unique":
        require(isinstance(data,list))
        return {"value":list(dict.fromkeys(data))}
    if kind == "sort":
        return {"value":sorted(data)}
    if kind == "count":
        return {"value":len(data)}
    require(kind == "copy")
    return {"value":data}
