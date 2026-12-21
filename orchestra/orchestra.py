"""ZENARA Orchestra 1.2.0. Invoke once, checkpoint transitions, then exit."""
import hashlib
import json
import os
import tempfile
import time
from contextlib import contextmanager
import bridge
import resources as res
import workflow as wf
from routing import require

VERSION="1.2.0"
ROOT = None  # Set by the adapter before any state access


def safe(path):
    require(not path.is_symlink() and not path.is_junction() and
            (not path.exists() or (path.is_file() and path.stat().st_nlink==1)))
    return path


def read(path):
    if not safe(path).exists():
        return {}
    obj=bridge.decode(path.read_bytes())
    require(isinstance(obj,dict) and obj and not bridge.sensitive(obj))
    return obj


def save(path,obj):
    safe(path)
    raw=json.dumps(obj,allow_nan=False,ensure_ascii=True,indent=1).encode()
    with tempfile.NamedTemporaryFile(dir=ROOT,delete=False) as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,path)


@contextmanager
def lock():
    with safe(ROOT/".orchestra.lock").open("a+b") as f:
        if os.name == 'nt':
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            yield
        finally:
            if os.name == 'nt':
                f.seek(0)
                msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(f, fcntl.LOCK_UN)


def transition(s,k,status,why=None):
    s["states"][k]=status
    s["events"].append(dict(time=int(time.time()),task=k,status=status,reason=why))


def checkpoint(path,s):
    s["usage"]=res.totals(s["attempts"])
    save(path,s)


def schedule(job,s,path,allow,*,production=None,validate=None):
    p = production or res.policy(job.get("budget"))
    routes,states = s["routes"],s["states"]
    cachefile = ROOT/".quota.json"
    cache = {}
    while batch:=wf.choose(job["tasks"],routes,states,p):
        items=[]
        for t in batch:
            k=t["id"]
            r=routes[k]
            try:
                data=wf.prepare(t,r,s["results"])
            except KeyError:
                transition(s,k,"blocked","missing_reference")
                continue
            tag=hashlib.sha256((job["id"]+"/"+k).encode()).hexdigest()[:20]
            if r["ai"]:
                if allow and r["owner"]!="codex" and not cache:
                    cache=read(cachefile)
                reason = ("codex_decision" if r["owner"]=="codex" else
                          "external_disabled" if not allow else
                          res.admit(r["owner"],data,s["attempts"],cache,p))
                if reason:
                    transition(s,k,"blocked",reason)
                    continue
                s["attempts"].append(dict(task=k,model=r["owner"],status="active",tag=tag,reserved=p["reserve"]))
            transition(s,k,"active")
            items.append((t,r,data,tag,p["max_seconds"],s["retries"].get(k,0)))
        if cache:
            save(cachefile,cache)
        checkpoint(path,s)
        for item,out in zip(items,wf.dispatch(items)):
            t,r,*_=item
            k=t["id"]
            error=out.get("error")
            if not error:
                try:
                    require(len(json.dumps(out["response"],allow_nan=False))<=64000 and
                            not bridge.sensitive(out["response"]))
                    if validate:
                        validate(out["response"])
                except (ValueError,RecursionError,TypeError,KeyError,OverflowError):
                    error="invalid_or_oversize"
            status="failed" if error else "completed"
            if r["ai"]:
                attempt=next(a for a in reversed(s["attempts"]) if a["task"]==k)
                attempt.update(status=status,tokens=out.get("total_tokens"),duration=out.get("duration_seconds"))
            if not error:
                payload=out["response"]
                s["results"][k]=({key:payload[key] for key in r["required"]}
                                 if r["ai"] else payload)
            transition(s,k,status,error)
            checkpoint(path,s)
    for k,state in states.items():
        if state=="pending":
            transition(s,k,"blocked","dependency")
    checkpoint(path,s)


def run(job,action="run",allow=False,target=None):
    require(not os.getenv(bridge.GUARD) and type(allow) is bool)
    routes=wf.plan(job)
    if action=="plan":
        return routes
    digest=hashlib.sha256(json.dumps(job,sort_keys=True).encode()).hexdigest()
    path=ROOT/(".job-"+job["id"].lower()+".json")
    with lock():
        if action!="status":
            require(not safe(ROOT/(".work-"+job["id"].lower()+".json")).exists())
        s=read(path)
        if not s:
            require(action=="run")
            s=dict(version=VERSION,id=job["id"],digest=digest,routes=routes,states={},results={},events=[],attempts=[],retries={})
            for k in routes:
                transition(s,k,"pending")
            checkpoint(path,s)
        if action=="status":
            require(s["digest"]==digest)
            return s
        require(s["version"] in ("1.0.0","1.1.0",VERSION) and s["digest"]==digest and s["routes"]==routes)
        if "active" in s["states"].values():
            for k,v in s["states"].items():
                if v=="active":
                    if routes[k]["ai"]:
                        transition(s,k,"blocked","uncertain_dispatch")
                    else:
                        transition(s,k,"pending","interrupted_local")
            for a in s["attempts"]:
                if a["status"]=="active":
                    a["status"]="uncertain"
            checkpoint(path,s)
            return s
        if action=="cancel":
            require(target in routes and s["states"][target] in ("failed","pending","blocked"))
            transition(s,target,"cancelled","operator")
            checkpoint(path,s)
            return s
        if action=="retry":
            require(target in routes and s["states"][target]=="failed")
            require(s["retries"].get(target,0)<res.policy()["manual_retries"])
            if routes[target]["ai"]:
                require(allow and next(e for e in reversed(s["events"]) if e["task"]==target)["reason"]=="missing_fields")
            s["retries"][target]=1
            transition(s,target,"pending","manual_retry")
        elif action!="run":
            require(action=="resume")
        if action in ("resume","retry"):
            for k,v in s["states"].items():
                if v=="blocked" and not any(e["task"]==k and e["reason"]=="uncertain_dispatch" for e in s["events"]):
                    transition(s,k,"pending","operator_resume")
        schedule(job,s,path,allow)
        return s
