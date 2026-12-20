"""Negative controls on metadata joins, not source readings.
Compare exact projections with a separate exhaustive assignment on this star-shaped sample.
"""
import json,gzip,calendar,datetime,re,sys,collections,itertools
from pathlib import Path
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
rows=json.load(gzip.open('sources.json.gz'))['rows'];notes=map(json.loads,gzip.open('probes.json.gz'))
byB=collections.defaultdict(list);byA=collections.defaultdict(set);byMonth=collections.defaultdict(set);out=[];cnt=collections.Counter()
for r,p in zip(rows,notes,strict=True):
 assert p['id']==r['id']
 if r['unit']=='printed integer':continue
 assert r['unit'] in ('day','day of month')
 dates=re.findall(r'\b(\d{4})-(\d\d)\b',r['scope'])
 if not dates:
  assert r['scope'].count('June 1981')==1;dates=[('1981','06')]
 (ym,)=dates;y,m=map(int,ym);l,h=r['domain'];assert l==1 and h==calendar.monthrange(y,m)[1]
 start=datetime.date(y,m,1);end=start+datetime.timedelta(days=h)
 assert end.day==1 and (end-datetime.timedelta(days=1)).month==m and h in (30,31)
 # Neighbor month with different length. A wrong axis need not change any observed label.
 bad=next(d for d in (start-datetime.timedelta(days=1),end,end+datetime.timedelta(days=31)) if calendar.monthrange(d.year,d.month)[1]!=h)
 wrong=calendar.monthrange(bad.year,bad.month)[1]
 a,b,t,u=[v[k][0][0] for v in (r['rules'],r['twin']['rules']) for k in 'ab']
 still=max(a,b,t,u,r['twin']['x'],*(x for x,w in r['worked']))<=wrong
 cnt['other_axis_all_fit']+=still;cnt['lost_ticks']+=max(0,h-wrong);cnt['extra_ticks']+=max(0,wrong-h)
 A,B=r['doc']['sha'],r['second']['sha']; assert all(re.fullmatch('[0-9a-f]{64}',k) for k in (A,B))
 opts=set(map(tuple,p['unknown_side_w']));assert opts==({(a,b),(b,a)} if a!=b else {(t,t),(u,u)}) and len(opts)==2
 byB[B].append((r['id'],A,a,b,opts));byA[A].add(B);byMonth[ym].add(b)
 out.append(dict(id=r['id'],scope_month=ym,days=h,synthetic_month=str(bad)[:7],synthetic_days=wrong,all_fit=still,
  replay=f'{y}-{m:02} ends on day {h}; substituting {bad.year}-{bad.month:02} would end on {wrong}. '+('Every original and twin mark and test point still fits.' if still else 'At least one mark or test point is lost.')))
assert max(map(len,byA.values()))==1 and not byA.keys()&byB.keys()
certs=[]
for B,edges in sorted(byB.items()):
 # Hold one B per digest. Each edge has two options, with distinct A and B. B determines its entire star.
 common=set.intersection(*[{b for a,b in opts} for _,_,_,_,opts in edges]);actual={b for _,_,_,b,_ in edges}
 assert len(actual)==1 and actual<=common
 candidates=[];collisions=[]
 for v in sorted(common):
  seen={};claims=[]
  for i,A,a,b,opts in edges:
   x,=[p for p,q in opts if q==v];claims.append([i,x,v])
   if A in seen and seen[A][0]!=x:collisions.append([seen[A][1],i,v,seen[A][0],x])
   seen[A]=x,i
  candidates.append(claims)
 # Brute-check in each repeated-A cluster: candidate must satisfy equality of A across rows.
 joint=set(common)
 for A in {z[1] for z in edges}:
  choices=[opts for _,k,_,_,opts in edges if k==A];assert len(choices)<=6
  feasible={case[0][1] for case in itertools.product(*choices) if len(set(case))==1}
  joint&=feasible
 assert joint==common-{c[2] for c in collisions}
 if not joint:
  assert collisions;cnt['infeasible_double_key_stars']+=1
 cnt['conflict_pairs']+=len(collisions);cnt['ambiguous_stars']+=len(common)>1
 cnt['ambiguous_items']+=len(edges) if len(common)>1 else 0
 certs.append(dict(second_sha=B,assignments=candidates,also_key_A=sorted(joint),A_conflicts=collisions,
   meaning='Each list assigns one B day per second digest. Conflicts are two IDs requiring different A days at a common first digest, not a contradiction in any text.'))
cnt.update(dict(items=len(out),stars=len(byB),first_keys=len(byA),months=len(byMonth),month_key_collisions=sum(len(z)>1 for z in byMonth.values())))
raw=(json.dumps(dict(summary=cnt,calendar=out,joins=certs),sort_keys=True,separators=(',',':'))+'\n').encode()
if sys.argv[1]=='stage':
 with open('date_trials.json','xb') as f:f.write(raw)
else:assert Path('date_trials.json').read_bytes()==raw
print('Calendar and joins',dict(cnt))
