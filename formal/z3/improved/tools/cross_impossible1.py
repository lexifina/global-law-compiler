"""No import of interval code. Pair-conflict and event-cell cross-check."""
import itertools as I,gzip,json,sys,hashlib as h,collections as C
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def read(f):return map(json.loads,open(f+'.jsonl'))
def key(x):return h.sha256((json.dumps(x,separators=(',',':'),sort_keys=True)+'\n').encode()).hexdigest()
programs=json.load(gzip.open('masks.json.gz'));names='box_from box_to row0_from row0_to row1_from row1_to'.split();count=0
for code,d in programs.items():
 z=d['z'];assert key(z)==code and len(d['spans'])==64
 pairs=[(i,j) for i in [0,2,4] for j in [1,3,5] if z[i]>z[j]]
 assert {tuple(sorted([names[i],names[j]])) for i,j in pairs}=={tuple(sorted(c)) for c in d['minimal_conflicts']}
 for mask,val in enumerate(d['spans']):
  active=[i for i in range(6) if not (1<<i)&mask];live=not any(i in active and j in active for i,j in pairs)
  assert live==bool(val)
  if live:
   valid=lambda x: min(z)<=x<=max(z) and all((x<=z[i] if i%2 else x>=z[i]) for i in active)
   a,b=val;assert valid(a) and valid(b) and not valid(a-1) and not valid(b+1) and a<=b
  count+=1
print('pair-conflict/live extrema',count)
def contains(z,x):return all(x in range(a,b+1) for a,b in zip(z[::2],z[1::2]))
def cells(z):
 l,h=z[:2];events=sorted({l,h+1,*z[2::2],*(n+1 for n in z[3::2])})
 ok=[(a,b-1) for a,b in zip(events,events[1:]) if contains(z,a)]
 return [ok[0][0],ok[-1][1]] if ok else None
manifest=map(json.loads,open('manifest.stage' if sys.argv[1]=='stage' else 'manifest.jsonl'))
batch=json.load(open('batch.json'));rows=json.load(gzip.open('sources.json.gz'))['rows'];seen=set();cnt=C.Counter()
for i,r,p,m,q in zip(batch['ids'],rows,read('plain'),manifest,read('official'),strict=True):
 assert i==r['id']==p['id']==m['original_id']==q['id'] and i not in seen;seen.add(i)
 assert not m['new_id'] and m['status']=='retired_plain' and m['Q_after']==m['Q_before']==q['q']==0
 assert m['points']==q['points'] and m['diagnostic']==key(p) and m['gates']=={k:q[k] for k in m['gates']}
 z,t=[r['domain']+sum(k['rules']['rows'],[]) for k in (r,r['twin'])]
 assert cells(z)==p['intersection'] and cells(t)==p['twin'] and bool(cells(z))!=bool(cells(t))
 assert key(z)==p['program_key'] and key(t)==p['twin_key'] and p['signal']==(cells(z) is None)
 neg,pos=(z,t) if p['signal'] else (t,z);a=p['union_fault_at'];b=p['clean_witness']
 assert contains(pos,b) and not contains(neg,a) and neg[2]<=a<=neg[3]
 assert not contains(z,p['outside_witness']);assert p['strict_overlap_lost_all']==(cells(pos)[0]==cells(pos)[1])
 cand=[]
 for j,dx in I.product(range(2,6),(-1,1)):
  v=z.copy();v[j]+=dx
  if not all(v[0]<=lo<=hi<=v[1] for lo,hi in zip(v[2::2],v[3::2])):continue
  if cells(v)==cells(z) or bool(cells(v))!=bool(cells(z)):continue
  if any(contains(v,x)!=contains(z,x) for x in [r['twin']['x']]+[x for x,h in r['worked']]):continue
  cand.append((names[j],v[j]))
 a=p['typo'];assert bool(cand)==bool(a)
 if a:
  assert (a['slot'],a['value']) in cand
  v=z.copy();v[names.index(a['slot'])]=a['value'];x=a['witness'];assert contains(z,x)==a['before']!=a['after']==contains(v,x)
 cnt['typo']+=bool(a);cnt['surplus']+=bool(p['held_surplus']);cnt['original L018']+='L018' in q['original']
assert len(seen)==batch['items'];print('event cells, controls, score joins',len(seen),dict(cnt))
