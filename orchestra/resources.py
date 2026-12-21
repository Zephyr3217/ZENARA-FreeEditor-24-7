"""Admission control. Reserve calls before dispatch, charge actuals when known."""
import time
from pathlib import Path
import bridge
from routing import require

DEFAULT = bridge.decode((bridge.ROOT/"policy.json").read_text(encoding="utf-8-sig"))
LIMITS = dict(max_calls=12,max_seconds=600,max_prompt=8000,token_budget=500000,
              reserve=100000,quota_ttl=900,five_hour_floor=100,weekly_floor=100,
              parallel=2,max_tasks=100,manual_retries=1)


def policy(overrides=None):
    p = dict(DEFAULT)
    for k,v in (overrides or {}).items():
        require(k in ("max_calls","max_seconds","max_prompt","token_budget","parallel") and
                type(v) is int and v <= p[k])
        p[k] = v
    require(set(p)==set(LIMITS))
    for k,v in p.items():
        require(type(v) is int and (0 if k in ("manual_retries","max_calls") else 1)<=v<=LIMITS[k])
    return p


def pool(model):
    return "Gemini Models" if model.startswith("gemini-") else "Claude and GPT models"


def quota(cache,p):
    now = time.time()
    if not 0 <= now-cache.get("at",0) < p["quota_ttl"]:
        cache.update(at=now, pools=bridge.get_quota())
    return cache["pools"]


def admit(model, prompt, attempts, cache, p):
    if len(prompt)>p["max_prompt"]:
        return "context_limit"
    if len(attempts)>=p["max_calls"]:
        return "call_limit"
    used = 0
    for a in attempts:
        if a.get("tokens") is None and a.get("status")!="active":
            return "unknown_usage"
        used += a["tokens"] if a.get("tokens") is not None else p["reserve"]
    if used+p["reserve"]>p["token_budget"]:
        return "token_limit"
    try:
        info = quota(cache,p)[pool(model)]
        for window in ("weekly","five_hour"):
            if info[window]["remaining_percent"] <= p[window+"_floor"]:
                return window+"_floor"
    except (ValueError, KeyError, OSError, bridge.subprocess.TimeoutExpired):
        return "quota_unavailable"
    return None


def totals(attempts):
    groups = {}
    for a in attempts:
        family = a["model"].rsplit("-",1)[0]
        g = groups.setdefault(family,dict(pool=pool(a["model"]),calls=0,known_tokens=0,
                                          missing=0,failures=0))
        g["calls"] += 1
        g["missing"] += a.get("tokens") is None
        g["known_tokens"] += a.get("tokens") or 0
        g["failures"] += a.get("status")=="failed"
    return groups

# Studio's explicit production context only. policy(overrides) remains downward-only.
def production_policy(name, model, attempts):
    cfg=bridge.decode((Path(__file__).with_name("production-profiles.json")).read_bytes())
    require(cfg["version"]==1)
    cap={"SIMPLE":2,"STANDARD":4,"COMPLEX_TEAM":6}[name]
    limits=cfg["profiles"][name]
    require(set(limits)=={"max_calls","token_budget"})
    for key, maximum in (("max_calls",cap),("token_budget",13000*cap)):
        require(type(limits[key]) is int and 0<limits[key]<=maximum)
    p=policy()
    family=model.rsplit("-",1)[0]
    sample=cfg["observed"].get(family,0)
    seen=[a["tokens"] for a in attempts if a.get("tokens") is not None and
          a["model"].rsplit("-",1)[0]==family]
    return dict(p,**limits, reserve=max([p["reserve"],sample]+seen), parallel=1, manual_retries=0)
