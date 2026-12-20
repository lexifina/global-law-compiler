"""Adapter from two anchored analyses. Does not fill missing fields from the other analysis."""
import json,sys,collections
from pathlib import Path
from bridge import sha,grounded
from roles import roles
from catalogue import root,T
from route import digest,canonical,text,lock,route,save_lock
from logic import require

def read(p):return json.loads(Path(p).read_text())
def once(p,v):
 p=Path(p);v=v if isinstance(v,str) else canonical(v)
 if p.exists():require(p.read_text()==v,'frozen '+str(p))
 else:p.write_text(v)

def doc(s,ref,lang):return dict(ref=ref,text=s,sha=sha(s),lang=lang)
def kit(r,s,start=0,end=None):
 require(len(s.encode())==r['end']-r['start'],'fragment range')
 end=len(s) if end is None else end;t=s[start:end];offset=lambda i:r['start']+len(s[:i].encode());u,v=offset(start),offset(end)
 return doc(t,r['prov_id']+' / '+r['file']+' @'+str(u)+':'+str(v)+' #'+r['sha'],r['lang'])

def A(d,i,j,v,reason):return [d,i,j,str(v),reason]
def B(d,t,i,j,v):return [str(v),d,len(t[:i].encode()),len(t[:j].encode())]

def combine(q,a,b,units,readings,one='syntax A',two='token B',scopes=None):
 k=q['type'];docs=q['docs'];common=dict(scope=T[k]['requires'],task=k,units=units,open=[],record=digest(docs));groups=[];grid=[]
 for r,names in zip(a,roles(k,[len(r) for r in a]),strict=True):
  row=[]
  for (d,i,j,v,n),(role,t) in zip(r,names,strict=True):
   row.append(dict(at=[d,i,j],role=role,read='interpret',quote=docs[d]['text'][i:j],reason=n,**{'as':v}))
  groups.append(row)
 for r,names in zip(b,roles(k,[len(r) for r in b]),strict=True):grid.append([[role,*cell] for (role,_),cell in zip(names,r,strict=True)])
 def basis(n):return dict(refs=list(range(len(docs))),because=n)
 u=dict(by=one,groups=groups,basis=basis(readings[0]),**common);v=dict(by=two,grid=grid,basis=basis(readings[1]),**common)
 if scopes:u['world'],v['trace']=scopes
 return {**q,'annotation':u,'transcript':v}

def trial(q,translate,truth):
 from logic import typecheck
 from fast import solve,replay
 try:c=grounded(translate(q))
 except (ValueError,KeyError,IndexError,StopIteration):
  if truth is None:return
  raise
 op=T[q['type']]['op'];x=typecheck(op,c['rows']);assert solve(op,x)==replay(op,x,sum(map(len,c['rows'])))==truth,(q['id'],c['rows'],truth)

def batch(folder,source,translate,checks,back,reader,corrupt=None):
 """Run in three launches: cards -> human stage -> --freeze -> --solve. No question solver on drafts."""
 root=Path(folder);checks();cards={};receipt={};reject={};bad={};drafts={};counts=collections.Counter()
 def add(i,d,plant=False):
  z=digest(d);j=z[:12];require(j not in receipt,'duplicate review');receipt[j]=[i,z]
  if plant:bad[j]=False
  cards[j]='CARD '+j+'\n'+'\n'.join('Side '+str(h+1)+' ('+d['sources'][h].rsplit(' (',1)[-1]+' '+s for h,s in enumerate(d['texts']))+'\n'+d['readback']+'\n'
 for q in source():
  i=q['id'];k=q['type'];require(i not in drafts and i not in reject,'id reused')
  try:c=grounded(translate(q))
  except (ValueError,KeyError,IndexError,StopIteration) as e:reject[i]=type(e).__name__+': '+str(e);continue
  drafts[i]=c;d=c['reader_card'];add(i,d)
  counts[k]+=1
  if corrupt and counts[k] in (1,5):add(i+' bad',corrupt(c),True)
 once(root/'review.txt','\n'.join(cards[j] for j in sorted(cards)));once(root/'receipt.json',receipt);once(root/'bad.json',bad);once(root/'refused.json',reject)
 print(counts,'drafts',len(drafts),'bad',len(bad),'refused',len(reject),'receipt',digest(receipt))
 mode=sys.argv[1:];require(mode in ([],['--freeze'],['--solve']))
 if not mode:return
 prior=read(root/'locked.json') if mode==['--solve'] else None
 v=read(root/back);require(set(v)==set(receipt),'missing reviews');require(all(v[j] is False for j in bad),'missed bad control')
 ok={}
 for i,c in drafts.items():
  j=c['receipt'][:12];require(receipt[j]==[i,c['receipt']]);
  if v[j] is not True:print('declined',i);continue
  c['approval']=dict(reader=reader,receipt=c['receipt'],faithful=True);l=lock(c);save_lock(l);ok[i]=l['sha256']
 once(root/'locked.json',ok);print('locks',len(ok),digest(ok))
 if prior is None:return
 require(prior==ok);tab={i:route(read('locks/'+h+'.json')) for i,h in ok.items()};once(root/'routed.json',tab)
 print(collections.Counter((drafts[i]['type'],z['answer']) for i,z in tab.items()),sum(z['cpu'] for z in tab.values()))
