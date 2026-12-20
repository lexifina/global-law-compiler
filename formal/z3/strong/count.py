from queue1 import *
import collections,datetime,hashlib
C=collections.Counter

def summary(roots):
 x=collections.Counter();kinds=collections.Counter();typed=set();asked=set();cc=set();src=set();meta={};y=collections.Counter();ns=set();u=collections.Counter()
 seen={};duplicate=C();dupes=C();signals=C();missing=C();reasons=C();calls=C()
 assert 'ukrun' not in roots and len(set(roots))==len(roots)
 for root in roots:
  for p in Path(root).glob('*/done.json'):
   if p.parent.name.endswith('.pending'):continue
   v=json.loads(p.read_text())
   if v.get('release')!='p2':continue
   path=v['path'];country=v['cc'];m=v['counts'];
   if root!='linked':
    assert meta.setdefault(path,v['sig'])==v['sig'];ns.add((path,country));y[root]+=1
   x.update(m);kinds.update({k[-1]:vv for k,vv in m.items() if k.startswith('kind_')})
   if not m.get('typed') and not m.get('kind_F'):continue
   chosen=set();n=0
   for b in pq.ParquetFile(p.parent/'rules.parquet').iter_batches(use_threads=False):
    for r in b.to_pylist():
     a=r['act']
     if r['kind']=='rule':
      t=(path,a,r['op']);typed.add(t)
      if r['status']=='tree':src.add(t)
     elif r['kind']!='join':
      n+=1;u[r['status']]+=1;cc.add(country);q=json.loads(r['payload'])
      ans=q['answer'];st=r['status'];k=q['kind'];op=q['op'];calls[op]+=1
      assert k==r['kind'] and st==q['status']==ans['status']
      if st=='unknown':reasons[root+':'+op+':'+hashlib.sha256(ans['words'].encode()).hexdigest()[:8]]+=1
      if st=='clear' and (not ans.get('nonempty') or not ans.get('control')):missing[root+':'+op]+=1
      digest=hashlib.sha256(json.dumps((path,a,k,op,q['args'],q['links']),sort_keys=True,separators=(',',':')).encode()).digest()
      if digest in seen:
       first,prev=seen[digest];assert prev==st;duplicate[first+'>'+root]+=1;dupes[k]+=1
      else:
       seen[digest]=root,st;signals[st]+=1
      for link in q['links']:
       z,key=link[:2] if root=='linked' else (a,link[0]);chosen.add((path,z,key))
   assert n==sum(vv for k,vv in m.items() if k.startswith('kind_'))
   assert len(chosen)==m['asked_provisions'],(p,len(chosen),m)
   asked.update(chosen)
 assert asked<=typed and sum(kinds.values())==sum(u.values())==sum(calls.values())
 now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
 print(json.dumps(dict(t=now,job='strong-core',countries=len(cc),rules_typed=len(typed),questions=sum(kinds.values()),candidates=u['candidate'],confirmed=0,refuted=0,by_kind=dict(kinds),best=[],next='Partial screened p2 only; supersedes all pre-screen totals. Raw signals, not errors. Two items at manual intake, no admissions. Excludes UK rerun. Continue typed coverage and checks.',provisions_asked=len(asked),tree_asked=len(src&asked),collections=dict(y),answers=dict(u),unique_questions=len(seen),unique_answers=dict(signals),unique_by_kind=dict(kinds-dupes),repeats=dict(duplicate),unknown_groups=dict(reasons),control_missing=dict(missing),operations=dict(calls))))
if __name__=='__main__':summary(sys.argv[1:] or ['run1','run2','linked'])
