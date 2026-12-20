from align.branch import *
from pathlib import Path
from time import process_time as cpu
import hashlib
P=Path
v=json.load(open('align/draw.json'))
assert hashlib.sha256(P('align/draw.json').read_bytes()).hexdigest()=='bbea60dc675b760779378769a59ec9afa804ec7de9e3cda180d7b98fee59cac5'
def put(name,s):
 f=P('align')/name
 if f.exists():assert f.read_text()==s
 else:f.write_text(s)
verdict={};blind=[];claims=[]
t0=cpu()
for t in v:
 try:y=process(t)
 except (KeyError,ValueError) as e:y=str(e) or 'invalid'
 verdict[t['id']]=y
secs=cpu()-t0
for t in v:
 card=t['id']+' '+t['cc']+'\n'+'\n'.join(d['lang']+' :: '+d['text'] for d in t['docs'])
 blind.append(card);ls=verdict[t['id']]
 if isinstance(ls,list) and ls:
  for z in ls:
   ticket=r.draft('parallel',z['packet'])[1];assert r.digest(ticket)==z['digest'];claims.append(card+'\nCLAIM: '+str(z['body'])+'\n'+z['packet']['pair']['annotation']['basis']['because']+'\n'+z['packet']['pair']['transcript']['basis']['because'])
print('CPU',secs,'rows',len(blind),'claims',len(claims))
put('claims.txt','\n\n'.join(claims));put('blind.txt','\n\n'.join(blind));put('draft.json',json.dumps(verdict,ensure_ascii=False))
