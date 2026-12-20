"""Closed gate supplement verifier. NOT semantic inference or producer-facing approval.
The owner audits content/independence then fixes the decision digest in the trusted profile.
No non-test decisions enrolled by this module. Invalid/stale packets abort publication.
"""
import json,hashlib,re
from pathlib import Path
from q2 import SPECIAL
AXES=('faithfulness','reuse','generality','robustness','scope')
EXTRA=('robust','target')
VERDICTS=('approve','changes needed','block')

def req(x):
    if not x:raise ValueError('unverified independent review packet')

def digest(b):return hashlib.sha256(b).hexdigest()
def sha(h):req(type(h)==str and re.fullmatch('[0-9a-f]{64}',h))
def text(x):req(type(x)==str and x.strip() and x==x.strip())
def shape(x,*names):req(type(x)==dict and set(x)==set(names))
def unique(pairs):
    req(len(dict(pairs))==len(pairs));return dict(pairs)

def read_pin(root,pin):
    sha(pin);p=Path(root)/pin
    req(not p.is_symlink() and p.is_file());raw=p.read_bytes()
    req(raw and digest(raw)==pin);return raw

def read_review(root,pin,item,kind,receipt,producer):
    """pin, item, kind, receipt SHA & producer are from the trusted gate only."""
    sha(receipt);text(item);text(producer);req(kind in ('lean','z3'))
    r=json.loads(read_pin(root,pin),object_pairs_hook=unique)
    shape(r,'id','kind','receipt','producer','axes','qualities','format')
    req((item,kind,receipt,producer,'angles1')==
        tuple(r[k] for k in ('id','kind','receipt','producer','format')))
    a=r['axes'];shape(a,*AXES);bad=set();seen=set();decisions={}
    def evidence(h):
        read_pin(root,h);req(h not in seen and h!=receipt);seen.add(h)
    for angle,j in a.items():
        shape(j,'reviewer','decision','reason','evidence','replacement')
        text(j['reviewer']);req(j['reviewer']!=producer);text(j['reason']);evidence(j['evidence'])
        d=j['decision'];req(d in VERDICTS);decisions[angle]=d
        if d!='approve':bad.add('audit')
        if d=='block' and angle=='reuse':
            text(j['replacement']);req(j['replacement']!=item);bad.add('unique')
        else:req(j['replacement'] is None)
    q=r['qualities'];req(type(q)==dict and set(q)<=set(SPECIAL)|set(EXTRA))
    req(not (bad and q))
    for h in q.values():evidence(h)
    return dict(qualities=tuple(sorted(q)),failed=sorted(bad),axes=decisions)
