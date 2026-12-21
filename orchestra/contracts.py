"""Closed contracts for text deliverables. No tools, projects or shell access."""
import re
import json
import math
import bridge
from routing import require

# category, instruction, required fields and character limits
SPECS = {
    'advice': ('creative','Propose a concise creative approach.',dict(proposal=1800,check=350)),
    'timing': ('creative','Give 1-32 ordered animation beats as beats array of {start,end,cue} in seconds. No overlap.',dict(beats=32,check=350)),
    'function': ('implement','Write one standalone named JavaScript function, seekable and deterministic. No imports, shell or external effects.',dict(code=6000,check=500)),
    'fixture': ('implement','Provide 1-12 concrete input and expected output JSON test cases as cases array of {input,expected}.',dict(cases=12,check=500)),
    'patch': ('implement','Return one exact nonempty literal before excerpt and its replacement after. No file path, imports or commands.',dict(before=4000,after=4000,check=500)),
    'correction': ('refactor','Correct only the evidenced defect. Return one exact nonempty literal before excerpt and replacement after. No path or commands.',dict(before=4000,after=4000,check=500)),
    'diagnosis': ('troubleshoot','Explain the likely root cause, evidence, and a non-executable diagnostic procedure.',dict(cause=900,evidence=600,procedure=1200)),
    'review': ('review','Review technical correctness. Give a verdict, evidence and required retest.',dict(verdict=250,evidence=1200,retest=600)),
    'analysis': ('complex','Analyze the failure and give the next bounded action.',dict(cause=900,evidence=600,procedure=1000)),
    'extract': ('extract','Extract only supported facts and provide a check.',dict(facts=1500,check=300)),
    'classify': ('classify','Classify the supplied cases and justify briefly.',dict(labels=800,check=300)),
    'handoff': ('architecture','Act as interim technical lead only. Preserve approved art. Specify one bounded next step and its verification. Never export.',dict(nextStep=1000,risk=500,check=600)),
}
BLOCK = re.compile(r'(?i)(?:[\\@]|://|\b(?:private|confidential|unpublished|sensitive|raw\s+(?:footage|recordings?|transcripts?)|secrets?|credentials|password|api.key|access.token|bearer|cookie)\b|[a-z]:/|(?:^|[\s=])/(?:[^\s/]+/|$)|\.\./|[\x00-\x08\x0b-\x1f\x7f\u202a-\u202e\u2066-\u2069])')
def clean(text,limit):
    require(isinstance(text,str) and text.strip() and len(text.encode())<=limit
            and not bridge.sensitive(text) and not BLOCK.search(text))
    return text

def prompt(kind,brief,criteria):
    role,instruction,fields=SPECS[kind]
    clean(brief,1500)
    clean(criteria,300)
    text=(instruction+' Plain strings unless specified, no markdown. Maximum lengths or counts: '
          +json.dumps(fields)+'. Acceptance: '+criteria)
    return role,text,list(fields)

def validate(kind,payload):
    fields=SPECS[kind][2]
    require(isinstance(payload,dict) and set(payload)==set(fields) and not bridge.sensitive(payload)
            and len(json.dumps(payload,allow_nan=False).encode())<=12000)
    for key,limit in fields.items():
        v=payload[key]
        if key in ('beats','cases'):
            require(isinstance(v,list) and 1<=len(v)<=limit)
            previous=0
            for row in v:
                require(isinstance(row,dict))
                if key=='cases':
                    require(set(row)=={'input','expected'} and len(json.dumps(row))<=800)
                else:
                    require(set(row)=={'start','end','cue'} and
                        all(type(row[k]) in (float,int) and math.isfinite(row[k]) for k in ['start','end'])
                        and previous<=row['start']<row['end']<=86400)
                    clean(row['cue'],200)
                    previous=row['end']
        else:
            require(isinstance(v,str) and v.strip() and len(v.encode())<=limit and
                    not re.search(r'[\x00-\x08\x0b-\x1f\x7f\u202a-\u202e\u2066-\u2069]',v))
    if 'before' in payload:
        require(payload['before']!=payload['after'])
    if 'code' in payload:
        require(re.match(r'^\s*function\s+[a-zA-Z_$][\w$]*\s*\(',payload['code']))
    return payload
