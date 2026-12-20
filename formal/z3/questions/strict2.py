"""Raw-only, context-filtered dispatcher. A receipt is a binding, NOT authentication."""
from frontend import expand,strict,canonical,checkdoc,require,signal,time,sys
from rounds import prepare,grounded,lexical
from route import T,identity,digest,lock,route,root,plan,text
from bridge import sha
from checkin.v2 import check
import copy
policy='contexts-2'

def view(k,q):
 require(k in T and q['type']==k and len(canonical(q).encode())<1200000)
 v=copy.deepcopy(q);offsets=[]
 def part(t,trim=True):
  if k=='body' and isinstance(t,str) and 0<len(t)<=4000 and t.isspace() and 'texts' in q:
   offsets.append(dict(start=0,end=len(t),original=sha(t),view=sha(t)))
   return t
  require(text(t) and len(t)<100000,'empty or long text')
  a=len(t)-len(t.lstrip(' \t\r\n')) if trim else 0
  b=len(t.rstrip(' \t\r\n')) if trim else len(t)
  o=t[a:b];require(text(o));offsets.append(dict(start=a,end=b,original=sha(t),view=sha(o)))
  return o
 if 'raw' in v:
  require(set(v)=={'type','raw'});ds=v['raw']['docs'];require(type(ds)==list and len(ds)<=4)
  for d in ds:
   checkdoc(d);d['text']=part(d['text']);d['sha']=sha(d['text'])
 else:
  require(k in lexical and type(q['texts'])==list and len(q['texts'])<=128,'raw profile or literal only')
  fields={'id','type','source','lang','texts'}
  require(set(v)==fields or set(v)==fields|{'parts','origin_sha'},'no experimental, mixed or ignored fields')
  v['texts']=[part(t,'parts' not in q) for t in q['texts']]
 return v,offsets

def draft(k,q):
 v,offsets=view(k,q);p=expand(k,v)
 context=check(k,v['raw'],p) if 'raw' in v else 'literal symptom only; no link to a target or completeness of a list is asserted'
 c=(prepare if 'texts'in v else grounded)(p)
 # show original untrimmed documents, provenance, task and the card but NOT the grid,
 # annotations, lock, solver output or changed metadata. Verify metadata independently.
 r=q.get('raw',q);docs=r.get('docs',r.get('parts',r.get('texts')))
 card=dict(task=k,policy=policy,context=context,source=r['source'],record=r['id'],
  binding=digest(q),originals=docs,views_in_codepoints=offsets,reading=c['reader_card'],
  instruction='Check each assertion against the originals. The view uses [start,end) within each original string. Check scope, parties, trigger, alternatives and unsupported assumptions. If not faithful decline. No claim of force or authenticity.')
 if 'lang' in r:card.update(language=r['lang'])
 return c,card

def dispatch(u,record=True):
 require(type(u)==dict);q={a:v for a,v in u.items() if a!='review'};k=q['type'];c,card=draft(k,q);receipt=digest(card)
 if 'review' not in u:return dict(**plan(k),answer='unknown',type=k,receipt=receipt,card=card,error='need independent check on this card')
 r=u['review'];require(set(r)=={'reader','faithful','receipt'} and r['faithful'] is True and r['receipt']==receipt,'wrong review')
 who=identity(r['reader']);e=c['evidence'];ids={identity(c[j]) for j in ['extractor','second_by']}
 if 'annotation' in e:ids|={identity(e[j]['by']) for j in ['annotation','transcript']}
 require(who not in ids,'need another reader')
 a=dict(reader=r['reader'],receipt=c['receipt'],faithful=True,outer=dict(original=q,policy=policy,review=r))
 l=lock(dict(c,approval=a));d=route(l,record);return dict(d,locked=l,receipt=receipt)

def replay(l,record=False):
 a=l['candidate']['approval']['outer'];require(a['policy']==policy)
 q=dict(a['original'],review=a['review']);return recheck(l,q,record)

def recheck(l,q,record):
 # Rebuild and compare the full lock BEFORE deciding (do not let a changed question through).
 k=l['candidate']['type'];r=q['review'];v={a:b for a,b in q.items() if a!='review'};c,card=draft(k,v)
 require(r['receipt']==digest(card));approval=dict(reader=r['reader'],receipt=c['receipt'],faithful=True,outer=dict(original=v,policy=policy,review=r))
 require(canonical(l)==canonical(lock(dict(c,approval=approval))),'different lock')
 return dispatch(q,record)

def serve():
 def stop(a,b):raise TimeoutError('packet CPU')
 signal.signal(signal.SIGPROF,stop)
 for s in sys.stdin.buffer:
  t=time.process_time();k=None;sig=None
  try:
   signal.setitimer(signal.ITIMER_PROF,5);require(len(s)<=4800000,'line cap');q=strict(s.decode());sig=digest(q)
   k=q.get('candidate',q)['type'];require(k in T)
   d=replay(q,True) if 'candidate' in q else dispatch(q)
  except Exception as ex:
   if type(k)!=str or k not in T:k=None
   d=dict(answer='unknown',error=(type(ex).__name__+': '+str(ex)[:150]).encode(errors='replace').decode(),**plan(k or ''))
  finally:signal.setitimer(signal.ITIMER_PROF,0)
  d.update(total_cpu=round(time.process_time()-t+d.get('child_cpu',0),6))
  log={k:d[k] for k in ('sha256','receipt','answer','total_cpu','check_result','method') if k in d}
  log.update(utc=time.strftime('%FT%TZ',time.gmtime()),policy=policy,type=k,packet=sig,state='check' if 'card' in d else 'run' if 'locked'in d else 'stop')
  with open(root/'checkin'/'events.jsonl','a') as f:f.write(canonical(log)+'\n')
  print(canonical(d),flush=True)
if __name__=='__main__':serve()
