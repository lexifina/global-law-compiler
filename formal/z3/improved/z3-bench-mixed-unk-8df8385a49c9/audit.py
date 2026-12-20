"""challenge timing rows without using the reported answer."""
import json,sys
from itertools import permutations,product
from collections import Counter,defaultdict
sys.path.insert(0,'../tools')
from multicut1 import cuts,dag
assert __debug__
s=json.load(open('sources.json')); C=json.load(open('certificates.json'))

def choices(c):
 var=list(map(tuple,c['variable']));fixed=set(map(tuple,c['always']))
 for m in c['masks']:
  assert 0<=m<1<<len(var)
  yield frozenset(fixed|{t for i,t in enumerate(var) if m>>i&1})

def small():
 # Brute all rank permutations on each simple three-node digraph, plus
 # every multiplicity 0..3 on two nodes. No packing assumptions here.
 for n,limit in [(3,2),(2,4)]:
  es=list(product(range(n),repeat=2))
  for freq in product(range(limit),repeat=len(es)):
   E=[t for t,w in zip(es,freq) for _ in range(w)]
   modes=defaultdict(set)
   for p in permutations(range(n)):
    lost=[(i,j) for i,j in E if p[i]>=p[j]]
    modes[len(lost)].add(frozenset(lost))
   c=cuts(n,E);assert c['minimum']==min(modes) and set(choices(c))==modes[min(modes)]
 # Two triangles share an arc; enumerating all edges in their union as
 # individually sufficient repairs would overstate the valid choices.
 c=cuts(4,[(0,1),(1,2),(2,0),(1,3),(3,0)])
 assert list(choices(c))==[frozenset({(0,1)})]

def cycle(src,n):
 key=src+':'+str(n);c=C['profiles'][key];assert n>=2
 chain=[(i,i+1) for i in range(n-1)]
 E=chain if src=='gen' else [(i,j) for i,j in s['tables'][src]['edges'] if i<n and j<n]
 assert c['occurrences']==len(E) and dag(n,[]) and dag(n,chain)
 assert not dag(n,chain+[(n-1,0)]) and dag(n,chain[1:]+[(n-1,0)])
 found=not dag(n,E);k=c['minimum'];assert found==(k>0)==(not dag(n,E[::-1]))
 simple=not dag(n,[(i,j)for i,j in E if i!=j]);assert simple==(k>c['loops'])
 # Check each reported optimum as a realizable orientation, not merely
 # whether the retained subgraph has too few edges to witness a cycle.
 freq=Counter(E);ch=list(choices(c));assert len(set(ch))==len(ch)>0
 for f in ch:
  assert f<=freq.keys() and sum(freq[t] for t in f)==k
  assert dag(n,[(j,i) if (i,j) in f else (i,j) for i,j in freq if i!=j])
  assert dag(n,[t for t in freq if t not in f])
 assert set.intersection(*map(set,ch))==set(map(tuple,c['always']))
 if src!='gen':assert set(freq)-set.union(*map(set,ch))==set(map(tuple,c['never']))
 witness='All vertices can be removed by repeatedly taking vertices with no incoming edge.'
 if found:
  ring=c['packing'][0];witness='The edges '+', '.join(f'{i} to {j}' for i,j in ring)+' require a rank smaller than itself.'
 return found,dict(replay=witness,certificate=key,minimum_deletions=k,optimal_sets=len(ch),after_loop_erasure=simple,
  clean='Ascending chain, no cycle.',fault=f'Add {n-1} to 0: strict increase back to 0 is impossible. Removing the first chain edge restores feasibility.',
  necessity='Each packed ring is deletion-minimal in isolation. '+('Any one deletion still leaves a cycle globally.' if k>1 else 'One deletion suffices.' if k else 'No deletion needed.'))

def duplicate(src,n):
 a=list(range(n)) if src=='gen' else s['tables'][src]['numbers'][:n];assert len(a)==n>=2
 def pair(xs):
  b=sorted((v,i) for i,v in enumerate(xs))
  return next(((i,j,v) for (v,i),(w,j) in zip(b,b[1:]) if v==w),None)
 p=pair(a);k=n-len(set(a));assert (p is not None)==(k>0)==(pair(a[::-1]) is not None)
 clean=list(range(n));bad=clean[:-1]+[0]
 assert pair(clean)==pair([])==pair(list(dict.fromkeys(a)))==None and pair(bad)==(0,n-1,0)
 witness='Every value occurs once.'
 if p:
  i,j,v=p;assert a[i]==a[j]==v and i!=j
  witness=f'Positions {i} and {j} both carry {v}.'
 return bool(p),dict(replay=witness,minimum_deletions=k,clean='Replace every value by its index: all distinct.',
  fault=f'Copy index 0 to position {n-1}: two zeroes.',necessity='At most one copy per value can stay; keeping its first copy attains the bound.',
  sensitivity='Historical duplicate z3 tests equality with unsat; unknown would also give false. Agreement does not establish raw solver status.')

def first_hole(intervals,stop):
 front=0
 for a,b in sorted(intervals):
  if a>front:break
  front=max(b,front)
 return front if front<stop else None

def gap(src,n):
 assert src=='gen' and n>0
 m=100*n;bands=[(i,i+100) for i in range(0,m,100)];mut=bands[:-1]+[(m-100,m-1)]
 assert first_hole(bands,m)==first_hole(bands[::-1],m)==first_hole(mut,m-1)==None
 assert first_hole(bands,m+1)==m and first_hole([],m)==0 and first_hole(mut,m)==m-1
 assert not any(l<=m-1<h for l,h in mut) and (m-1)//100==n-1
 return False,dict(replay=f'For every integer from 0 through {m-1}, quotient by 100 is between 0 and {n-1} and remainder between 0 and 99.',
  clean=f'Adjacent bands cover the full domain. Extend it one step and {m} is exposed.',fault=f'Reduce the last exclusive end to {m-1}: that integer becomes uncovered.',
  necessity='Every band has a private left endpoint. Changing individual endpoints invalidates a quotient-only test: the mutant still has a valid quotient. No historical mutant passed into div or exists.')

def fits(demand,slots):return all(0<=d<=slots for d in demand)

def one_block(k):
 # Local clause necessity. Represent a witness by one chosen column per
 # active row. Check failures by constructing occupancy, not clauses.
 def failures(choices):
  a=defaultdict(list);absent=[]
  for i,c in enumerate(choices):
   if c is None:absent.append(i)
   else:assert 0<=c<k;a[c].append(i)
  return absent,[(i,j,c) for c,v in a.items() for i in v for j in v if i<j]
 for i in range(k+1):
  assert failures([None if t==i else t-int(t>i) for t in range(k+1)])==([i],[])
  for j in range(i+1,k+1):
   for c in range(k):
    free=iter(x for x in range(k) if x!=c)
    assert failures([c if t in (i,j) else next(free) for t in range(k+1)])==([] ,[(i,j,c)])
 return k+1+k*k*(k+1)//2

def pigeon(task,src,n):
 assert src=='gen' and n>0
 k,g=(n,1) if task=='inject' else (6,n)
 d=[k+1]*g;clean=[k]*g;one=clean.copy();one[-1]+=1
 assert not fits(d,k) and fits(clean,k) and not fits(one,k) and not fits(one[::-1],k)
 assert fits([],k) and fits([0]*g,k) and fits(d,k+1)
 d[0]-=1;assert fits(d,k)==(g==1)
 return False,dict(replay=f'Each of {g} disjoint blocks needs {k+1} distinct occupied slots but has only {k}. Multiple choices per row cannot help.',
  clean=f'Omit the last demand in each block and put row i in slot i. Adding one slot per block also works.',
  fault='Restore one omitted row: that block alone contradicts capacity.',local_single_clause_release_witnesses=one_block(k),
  necessity='Each local clause is needed in isolation. '+('One block suffices for failure: changing just one cannot repair the conjunction.' if g>1 else 'One block only.'),
  erasure='Erase labels, keep counts: impossible. Erase mandatory demands: empty assignment works.')

why={
 'duplicate':'Fixed distinctness; compare a sorted list or set, not two readings of legal values.',
 'cycle':'Unconditional edge list; use graph traversal. No live guards, event meaning or priority semantics.',
 'gap':'Contiguous coverage follows from the generator, not extracted endpoints.',
 'inject':'Fixed overload follows from counts alone. Nothing sets legal membership or capacity.',
 'blocks':'Conjunction of identical fixed overloads. More copies scale work, not the decision.'}
prior={'duplicate':'set','cycle':'kahn','gap':'sweep','inject':'count','blocks':'count'}
run='proofimp-z3-20261217-1040'

def review(task,example,links,measured):
 peer=links[0];return dict(reviewer=run,subject='Hostile triage of historical timing only; not independent admission.',
  faithfulness=['block','Recover the workload without its answer. '+example['replay']+' No independent lawful domain; benchmark scope is accurate.'],
  reuse=['block',f'Compared across methods and reversed inputs or relabelled rows; same Boolean as formal/bench.py:do:{task}:{prior[task]} for this generator, not the same timing. Representative selected ID: {peer}.'],
  generality=['block',example['necessity']+' '+why[task]],
  robustness=['changes needed','Replace historical solver with constructive check; '+('no historical decision to compare.' if measured is None else 'same Boolean on completed record.')+' Twin evidence is for plain replay, not the historical executable.'],
  scope=['block','Removing proof credit loses no legal distinction: keep runtime and timeout observations only.'])

def main():
 small();peers=defaultdict(list);memo={}
 def key(x):return x['task'],x['source'],x['n']
 for r in s['rows']:peers[key(r['workload'])].append(r['id'])
 assert len(peers)==55
 for r in s['rows']:
  x=r['workload'];t,src,n=k=key(x);q=r['quality'];i=r['id']
  assert q['original']==q['remaining']==[] and q['diagnostic']=='timing' and len(q['failed'])==13
  if t=='cycle':assert C['used'][src+':'+str(n)]==peers[k]
  if k not in memo:
   memo[k]=pigeon(t,src,n) if t in ('inject','blocks') else {'gap':gap,'cycle':cycle,'duplicate':duplicate}[t](src,n)
  predicted,trace=memo[k]
  measured={'true':True,'false':False,'timeout':None}[x['result']]
  assert measured is None or measured==predicted
  assert json.loads(r['audit']['composition'])['result']==('unknown' if measured is None else 'returned')
  m=dict(original_id=i,new_id=None,status='retired',quality_version=q['version'],original_codes=q['original'],remaining=q['remaining'],
   gates={a:q[a] for a in ['verified','failed']},points=q['points'],before_q=q['q'],after_q=q['q'],excellent_before=q['excellent'],excellent_after=q['excellent'],
   evidence=q['evidence'],benchmark_span=r['span'],benchmark_sha=r['sha256'],task=t,method=x['method'],source=src,n=n,peers=peers[k],
   measured=measured,plain_prediction=predicted,probe=trace,review=review(t,trace,peers[k],measured),
   change='Retire as proof. Preserve timing separately from plain replay.'+(' Attach minimum occurrence-deletion sensitivity.' if t=='cycle' else ''),
   why='Timing, no dual legal readings or binding. '+why[t]+(' No decision returned.' if measured is None else ''))
  print(json.dumps(m,separators=(',',':'),sort_keys=True))
if __name__=='__main__':main()
