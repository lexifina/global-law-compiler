"""The dispatcher must refuse what it cannot answer: every malformed or unapproved line gives `unknown` with an error, and
never a card or a lock. glc-prov: method
test_dispatch.py also replays the approved examples of each question; those hold source text and stay outside this repository."""
import json,subprocess as sp,sys
from catalogue import T
from auto import auto

BAD=['null','[]','7','"not an object"','{','NaN','{"type":{}}','{"type":"open","type":"open"}','{"type":"no such question"}']
for k in T:
 BAD+=[json.dumps(q) for q in (dict(type=k),dict(type=k,raw={}),dict(type=k,docs=[],annotation={},transcript={}),
  dict(candidate=dict(purpose='fixture',type=k)),dict(type=k,approval=dict(reader='x',receipt='0'*64,faithful=True)))]
r=sp.run([sys.executable,'-B','frontend.py'],input='\n'.join(BAD)+'\n',text=True,stdout=sp.PIPE,check=True,timeout=160)
out=[json.loads(x) for x in r.stdout.splitlines()]
assert len(out)==len(BAD)
for q,x in zip(BAD,out):assert x['answer']=='unknown' and x.get('error') and not {'card','locked'}&x.keys(),(q,x)
n=0
for k in T:
 for q in (dict(type=k),dict(candidate=dict(purpose='fixture',type=k)),dict(type=k,docs=[])):
  try:x=auto(q)
  except Exception:continue
  assert x['answer']=='unknown' and x.get('error') and not {'card','locked'}&x.keys(),(q,x);n+=1
print(len(T),'questions',len(BAD),'refused lines',n,'refused calls')
