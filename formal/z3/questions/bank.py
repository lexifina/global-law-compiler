"""Export the practice book from independently reviewed development panels. Never relabel or refreeze."""
import json,time,collections,importlib,copy
from catalogue import root,T,read
from route import lock,digest,canonical,external,run_locked
from rounds import prepare,grounded
from frontend import expand,source,folders,auto,strict,extras

def stream():
 for m in ['validation','extra']+list(dict.fromkeys(source.values())):
  f=folders.get(m,m);tab=read(f+'/routed.json');idx=read(f+'/locked.json')
  if f not in ['validation','extra']:
   mod=importlib.import_module(m)
   es=list(mod.source() if hasattr(mod,'source') else mod.sample() if hasattr(mod,'sample') else read(f+'/sample.json'))
   lookup={q['id']:q for q in es};assert len(lookup)==len(es)
  for i,z in idx.items():
   l=read('locks/'+z+'.json');c=l['candidate'];e=c['evidence'];k=c['type'];d=tab[i]
   if e.get('change') or i.endswith('x'):continue
   if f in ('validation','extra'):
    q=e
   else:
    u=lookup[i].copy()
    if f=='bilingual':
     u.update(type=k,source=e['source'],event=e['annotation']['basis']['because'].split('count for: ')[1].split('. A hypothetical')[0])
    if f=='events':
     u.update(first=read(f+'/first.json')[i],second=read(f+'/second.json')[i],readers=[e['annotation']['by'],e['transcript']['by']])
    q=dict(type=k,raw={a:b for a,b in u.items() if a not in {'refs','kind'}})
   yield f,i,dict(q,approval=c['approval']),l,d

def replay(q,l,d,damage=False):
 k=q['type'];p=expand(k,q).copy();approval=p.pop('approval');c=(prepare if 'texts' in p else grounded)(p)
 assert canonical(lock(dict(c,approval=approval)))==canonical(l),q['type']
 assert d['sha256']==l['sha256'] and d['readback']==l['readback'];v=run_locked(l)
 assert all(d[h]==val for h,val in v.items()),(k,q.get('id',''),d['answer'],v)
 if not damage:return
 a=copy.deepcopy(q);a.pop('approval');y=auto(expand(k,a));assert y['receipt']==c['receipt'] and y['answer']=='unknown' and y['card']==c['reader_card']
 b=copy.deepcopy(q);b['approval']['receipt']='0'*64;assert auto(expand(k,b))['answer']=='unknown'
 b=copy.deepcopy(q)
 if 'raw' in b:b['raw']['docs'][0]['text']+='9'
 else:b['texts'][0]+='9'
 try:y=auto(expand(k,b))
 except Exception:return
 assert y['answer']=='unknown' and 'locked' not in y

def readset(k,name):
 return [strict(s) for s in (root/'autoform'/k/(name+'.jsonl')).read_text().splitlines()]

def verify(k):
 qs=readset(k,'examples');worked=readset(k,'worked');assert len(qs)==len(worked)==5
 for q,d in zip(qs,worked):
  assert q['type']==k
  if T[k]['op'] in external:
   out=auto(expand(k,q));assert out['answer']==d['answer']=='unknown' and d['requires']==out['error'];continue
  l=read('locks/'+d['sha256']+'.json');assert l['candidate']['type']==k
  replay(q,l,d,True)

# Referrals: a real fragment and question to ask, NOT examples of defects.
handoff={'truncation':'body','spelling':'doubled','intention':'locator','general':'duties','reliance':'ended','judgment':'constitutional','meaning':'parallel','open':'powers','reservations':'treaty_date'}

def choose(cases):
 # keep different text tuples ahead of repeated wording, prioritize alarms for illustration
 s=sorted(cases,key=lambda t:(t[4]['answer']!='signal',t[0],t[1]));chosen=[];refs=set();texts=set()
 for unique in [True,False]:
  for rec in s:
   f,i,q,l,d=rec;e=l['candidate']['evidence'];h=digest(e.get('docs',e.get('parts')));t=digest(l['candidate']['quotes'])
   if h in refs or unique and t in texts:continue
   chosen.append(rec);texts.add(t);refs.add(h)
   if len(chosen)==5:return chosen,len(texts)
 raise ValueError((cases[0][2]['type'],len(refs)))

def export():
 t=time.process_time();groups=collections.defaultdict(list);out={};pairs=set()
 for rec in stream():
  f,i,q,l,d=rec;k=q['type'];assert (f,i) not in pairs;pairs.add((f,i))
  try:replay(q,l,d)
  except Exception:print('failure',f,i,k);raise
  groups[k].append(rec)
 print('complete locked replay',len(pairs),'from',len(groups),'formal types')
 for k in T:
  p=root/'autoform'/k;h=handoff.get(k,k);sel,n=choose(groups[h]);out[k]=dict(chosen=n,available=len(groups[h]),donor=h);qs=[];ds=[]
  for f,i,q,l,d in sel:
   if h==k:
    qs.append(q);ds.append({a:d[a] for a in ['answer','check_result','method','check','cpu','readback','sha256','legal','scope']}|dict(panel=f,id=i))
   else:
    e=l['candidate']['evidence'];qs.append(dict(type=k,source=e['source'],id=f+':'+i,fragments=e.get('docs',e.get('parts'))));ds.append(dict(answer='unknown',requires=T[k]['requires'],example_only='Obtain the missing evidence. This is not a finding.'))
  for name,rows in [('examples',qs),('worked',ds)]:
   (p/(name+'.jsonl')).write_text(''.join(canonical(a)+'\n' for a in rows))
  verify(k)
 print('sets',len(out),'repeated wording',[(k,d['chosen']) for k,d in out.items() if d['chosen']<5]);print('export_and_test_cpu',round(time.process_time()-t,5))
 (root/'book.json').write_text(canonical(out))
if __name__=='__main__':export()
