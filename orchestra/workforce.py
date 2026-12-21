"""Append-only Studio work under Orchestra's existing global dispatch lock."""
import hashlib
import json
import os
from pathlib import Path
import re
import bridge
import contracts
import resources
import routing
import workflow


class Pause(Exception):
    pass


def guard(condition, reason):
    if not condition:
        raise Pause(reason)


def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,allow_nan=False).encode()).hexdigest()


def profile(data):
    name=data.get('profile')
    hard=data.get('hard') is True
    calls=data.get('expected',1)
    guard(type(calls) is int and 1<=calls<=6,'invalid_workload')
    if not name:
        name=('COMPLEX_TEAM' if calls>4 and hard and data['mode']=='TEAM'
              else 'STANDARD' if calls>2 else 'SIMPLE')
    guard(name in ('SIMPLE','STANDARD','COMPLEX_TEAM'),'invalid_profile')
    guard(name!='COMPLEX_TEAM' or (hard and (data['mode']=='TEAM' or data.get('explicitBudget') is True)),
          'complex_team_scope')
    return name


def task(data):
    item=data['task']
    guard(set(item)<=set('id type depends criteria evidence'.split()),'unknown_task_fields')
    k=item['id']
    guard(re.fullmatch('[a-z][a-z0-9_-]{0,39}',k) and k not in {'constructor','prototype'},'invalid_task_id')
    kind=item['type']
    guard(kind in contracts.SPECS,'invalid_contract')
    if kind=='handoff':
        guard(data.get('handoff') is True,'handoff_not_authorized')
    approved=data.get('authorization')=='approved-brief'
    guard(approved or data.get('action')=='plan','external_not_authorized')
    brief=data.get('brief','')
    if not approved:
        guard(not brief,'scope_mismatch')
        brief='Local planning placeholder only'
    if kind in ('diagnosis','correction'):
        proof=contracts.clean(item.get('evidence'),300)
        brief=brief+'\nObserved defect: '+proof
    else:
        guard('evidence' not in item,'unexpected_evidence')
    category,text,keys=contracts.prompt(kind,brief,item['criteria'])
    hard=data.get('hard') is True
    if kind=='handoff' and not hard:
        category='troubleshoot'
    if kind=='review' and not hard:
        category='complex'
    model=routing.PROFILES[category][0]
    if hard and category in ('review','architecture','complex','troubleshoot'):
        model=model.rsplit('-',1)[0]+'-high'
    deps=item.get('depends',[])
    guard(isinstance(deps,list) and len(deps)<=8 and all(routing.KEY.fullmatch(d) for d in deps),'bad_dependency')
    t=dict(id=k,kind=category,prompt=text,keys=keys,data=brief,model=model,
           complexity='hard' if hard else 'routine')
    return t,kind,deps


def receipt_path(o,ledger,pid):
    guard(ledger.is_absolute() and ledger.resolve()==ledger and not ledger.drive.startswith('\\'),'unsafe_ledger')
    return o.safe(ledger/(pid+'.v11'))


def seal(o,s,path,receipt):
    # Persist intent and a cross-installation fence BEFORE any remote operation.
    # A torn write quarantines the production. Never recreate missing receipts.
    o.checkpoint(path,s)
    receipt.parent.mkdir(parents=True,exist_ok=True)
    with receipt.open('x' if len(s['journal'])==1 else 'a',encoding='ascii') as f:
        f.write(digest(s['journal'][-1])+'\n')
        f.flush()
        os.fsync(f.fileno())


def load(o,pid,ledger):
    path=o.safe(o.ROOT/('.work-'+pid+'.json'))
    receipt=receipt_path(o,ledger,pid)
    old=o.read(o.ROOT/('.job-'+pid+'.json'))
    legacy=o.safe(ledger/(pid+'.sha256'))
    guard(not legacy.exists() or (old and old['digest']==legacy.read_text('ascii')),'lost_legacy_state')
    s=o.read(path)
    guard(bool(s)==receipt.exists(),'missing_work_checkpoint')
    if not s:
        guard(not old or (old['id']==pid and all(x=='completed' for x in old['states'].values())),
              'reconcile_legacy_first')
        s=dict(version='1.2.0',id=pid,parent=digest(old),routes=dict(old.get('routes',{})),
               states=dict(old.get('states',{})),results={},events=[],retries={},journal=[],
               attempts=list(old.get('attempts',[])))
    else:
        guard(s['id']==pid and s['version'] in ('1.1.0','1.2.0') and s['parent']==digest(old),'lineage_changed')
        guard(s['journal'] and receipt.read_text('ascii').splitlines()==[digest(x) for x in s['journal']],
              'receipt_mismatch')
        guard(s['attempts'][:len(old.get('attempts',[]))]==old.get('attempts',[]),'history_mismatch')
        guard(s['profile']==s['journal'][0]['profile'],'profile_mismatch')
        guard(s['usage']==resources.totals(s['attempts']),'usage_mismatch')
        guard(len(s['attempts'])==len(old.get('attempts',[]))+sum(s['states'][r['id']] in
              ('active','completed','failed') for r in s['journal']),'inconsistent_attempts')
        for row in s['journal']:
            k=row['id']
            guard(s['routes'][k]['owner']==row['owner'],'owner_mismatch')
            attempts=[a for a in s['attempts'] if a['task']==k]
            guard(len(attempts)==(0 if s['states'][k] in ('blocked','pending') else 1),'attempt_mismatch')
            guard(all(a['model']==row['owner'] and a['status']==s['states'][k] for a in attempts),
                  'attempt_state_mismatch')
            if s['states'][k]=='completed':
                contracts.validate(row['kind'],s['results'][k])
    return s,path,receipt


def report(s):
    attempts=s['attempts']
    return dict(job=s['id'],profile=s.get('profile'),states=s['states'],tasks=s['journal'],
                attempts=len(attempts),usage=resources.totals(attempts),
                knownTokens=sum(a.get('tokens') or 0 for a in attempts),
                unknown=sum(a.get('tokens') is None for a in attempts),
                lastEvents=s['events'][-4:],accepted=False,newAttempts=0)


def handle(o,data):
    guard(not os.getenv(bridge.GUARD),'recursive_worker')
    pid=data['id']
    guard(re.fullmatch('studio-[0-9a-f]{32}',pid),'bad_production')
    guard(data['mode'] in ('AUTO','TEAM'),'solo')
    action=data['action']
    # Only a pre-approved, exact assignment may take the one-call path.
    # Repeat planning under the same immutable assignment. run rechecks the
    # journal digest under lock, including intervening admissions.
    if action=='execute':
        guard(data.get('approved') is True and data.get('authorization')=='approved-brief',
              'explicit_scope_required')
        guard(data['task']['type'] in ('function','fixture','diagnosis','patch','correction',
              'review','extract','classify','analysis'),'director_required')
        planned=handle(o,dict(data,action='plan'))
        if planned['status']!='planned':
            return planned
        return handle(o,dict(data,action='run',planHash=planned['planHash']))
    guard(action in ('plan','run','status','detail'),'unsupported_action')
    ledger=Path(data['ledger'])
    with o.lock():
        s,path,receipt=load(o,pid,ledger)
        info=report(s)
        if action=='detail':
            key=data['task']['id']
            guard(key in s['results'] and s['states'][key]=='completed','no_validated_result')
            return dict(status='detail',task=key,deliverable=s['results'][key],accepted=False,newAttempts=0)
        if action=='status':
            return dict(info,status='checkpoint',deliverables=s['results'])
        guard(not any(e['reason'] in ('timeout','process_error','logging_failure','uncertain_dispatch')
                      for e in s['events']),'uncertain_dispatch')
        guard(not {'active','pending'} & set(s['states'].values()) and
              not any(a['status'] in ('active','uncertain') for a in s['attempts']),'uncertain_dispatch')
        t,kind,deps=task(data)
        k=t['id']
        signature=digest([kind,t['data'].strip(),data['task']['criteria'].strip()])
        for row in s['journal']:
            if row['signature']==signature:
                guard(row['depends']==deps and (k not in s['states'] or row['id']==k),'changed_dependencies_or_id')
                return dict(info,status='reused' if s['states'][row['id']]=='completed' else 'held',
                            task=row['id'],deliverable=s['results'].get(row['id']))
        guard(k not in s['states'],'immutable_task')
        guard(all(s['states'].get(d)=='completed' for d in deps),'unmet_dependency')
        guard(len(s['journal'])<24,'graph_limit')
        if kind=='correction':
            guard(sum(r['kind']=='correction' for r in s['journal'])<2,'correction_limit')
            guard(all(r.get('evidence')!=digest(data['task']['evidence']) for r in s['journal']
                      if r['kind']=='correction'),'new_evidence_required')
        if s.get('profile'):
            guard(data.get('profile') in (None,s['profile']),'budget_change')
            name=s['profile']
            guard(name!='COMPLEX_TEAM' or data['mode']=='TEAM' or data.get('explicitBudget') is True,'team_scope')
        else:
            name=profile(data)
        p=resources.production_policy(name,t['model'],s['attempts'])
        job=dict(id=pid,tasks=[t])
        route=workflow.plan(job)[k]
        guard(route['owner']==t['model'],'director_required')
        guard(len(s['attempts'])<p['max_calls'],'call_limit')
        guard(not info['unknown'],'unknown_usage')
        guard(info['knownTokens']+p['reserve']<=p['token_budget'],'token_limit')
        row=dict(id=k,kind=kind,owner=t['model'],signature=signature,depends=deps,profile=name,
                 evidence=digest(data['task'].get('evidence')),reservation=p['reserve'])
        plan=digest([pid,s['parent'],s['journal'],row,t,data['mode'],data.get('authorization'),p])
        if action=='plan':
            return dict(info,status='planned',proposed=row,planHash=plan,limits=p,
                        workerInstalled=bridge.WORKER is not None)
        guard(data.get('planHash')==plan,'stale_or_unapproved_plan')
        guard(bridge.WORKER is not None,'worker_unavailable')
        guard(data.get('allowWorker') is True,'worker_permission_required')
        bridge.directory()
        s['profile']=name
        s['routes'][k]=route
        s['journal'].append(row)
        o.transition(s,k,'pending')
        seal(o,s,path,receipt)
        o.schedule(job,s,path,True,production=p,validate=lambda value:contracts.validate(kind,value))
        out=report(s)
        out.update(status='director_review' if s['states'][k]=='completed' else 'fallback',
                   newAttempts=out['attempts']-info['attempts'],task=k,deliverable=s['results'].get(k))
        return out
