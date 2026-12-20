"""Frozen snapshot exception for the 23:27 tiers only. A manifest of reviewed reduced claims, NOT a way to admit another file or card."""
from pathlib import Path as P
import pyarrow as pa,pyarrow.parquet as pq
import gzip,hashlib,collections,json,sys
pa.set_io_thread_count(1);pa.set_cpu_count(1)
if not __debug__:raise RuntimeError('assertions required')
b=P('proofs/register');j=lambda n:json.loads((b/n).read_bytes());h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();proofs={}
for n,a in [('audit.parquet','366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541'),('axioms.json','7c151b1d29b6b46ee61eb29503cb61f196f2b235551ce7cf2f94497075a69a49'),('dropsummary.json','9668628b4ca05df761c755f503595f9d35db98fefe0513eab41b87a1df41da10'),('groundsum.json','d69cfed1a93568cc7890af8d42cc2f4ee28c40c9b5305c1d47c0c94be6b39cee'),('seamstats.json','028c89763226120fdfa2065d0487935e0f9cb1c57d032671c607e4a9775b18ad')]:
 assert h(b/n)==a,n;proofs[n]=a
def frame(f):return pq.read_table(b/f,use_threads=False).to_pylist()
r=frame('audit.parquet');assert len(r)==len({x['id']for x in r})==10566;ax=j('axioms.json');ds=j('dropsummary.json');gs=j('groundsum.json');ss=j('seamstats.json')['single_law_attacks'];assert len(ax)==338 and ds['rc']==gs['rc']==0 and ss['tests']==200
for f,o in [('StrictDrop',ds),('Ground',gs)]:
 for name,t in [(f+'.lean','sha'),(f+'.log.gz','log')]:
  assert (h(b/name) if t=="sha" else hashlib.sha256(gzip.decompress((b/name).read_bytes())).hexdigest())==o[t],name;proofs[name]=o[t]
assert h(b/'Seams.lean')==ss['module'];proofs['Seams.lean']=ss['module']
BLOCK=set('L001 L002 L003 L004 L005 L006 L012 L015 L016 L019'.split());WEAK=set('L007 L008 L010 L011 L013 L014 L017 L018'.split()); C=collections.Counter
# L003: fixture inputs and signs made together; L004: labelled controls used to supply the check; no promotion on numerical agreement. L007: keep only abstract consequences.
rep=P('proofs/repair');v1=rep/'overlay.json'
assert h(v1)=='b52358fba2ad1d7eb3479b1a980e0d865d10efebf690dcc3505c0f9a92dcd16b';proofs['v1']=h(v1)
patch={v['id']:v for v in json.loads(v1.read_bytes())};assert len(patch)==3363 and all(v['clear']==['L018']and not any(v[k]for k in ('two_readings','search','used'))for v in patch.values())
parts=C('held'if v['evidence'][0]=='held.gz'else'packet'for v in patch.values());assert parts=={'held':277,'packet':3086}
rows=[];types=collections.defaultdict(list);excluded=[]
for x in r:
 if x['kind']=='family':continue
 f=x['family'];i=x['id'];z=x['kind']=='Z3';c=set(x['codes'].split());assert c<=BLOCK|WEAK|{'L009'};e=json.loads(x['evidence']);ex=x['grade']=='benchmark'
 if z:
  k='timing' if ex else 'plain' if 'L017'in c else 'solver'
  if k!='timing':
   if f.startswith('kit:'):
    y=e['lift'];assert y['passed']and y['ok']and y['fixed']==y['second']==y['plus']==e['attack']['both']and y['box']=='sat'and y['point_xor']=='unsat'
   else:
    assert e['double']and all(t['status']==t['second'] and t['status'] in ('sat','unsat')for t in e['double'])
   assert (e.get('box')!='unsat')==('L012'not in c)
 else:
  assert i in ax and set(ax[i])<={'propext','Classical.choice','Quot.sound'}and ds['files'][e['path']]==e['sha']
  k='test'if f=='tests'else 'duplicate'if 'L009'in c else f
 original=sorted(c);p=patch.get(i,{});assert not p or 'L018'in c;c-=set(p.get('clear',[]))
 hard=sorted(c&BLOCK);ok=not hard and k in ('plain','solver','general','single_law')and x['grade']!='archive'
 strong=ok and not(c&WEAK)and all(p.get(v)is True for v in ['two_readings','used','search'])
 q=dict(id=i,group=k,family=f,original=original,blocked=hard,sound=ok,strong=strong,remaining=sorted(c),scope='Numerical claim about the expression as supplied' if z else 'Mathematics only; uses the displayed definitions and premises');rows.append(q)
 if k=='solver':types[f].append(q)
summary={'address':parts};assert len(rows)==10467
assert h(b/'v1partition.gz')=='54dbacd19fda9b93bfbe74b52aa76eb5d5d6059377dcc1850e15f5250215ed38'
for m,n in zip(rows,map(json.loads,gzip.open(b/'v1partition.gz')),strict=True):
 assert all(m[k]==n[k] for k in ('id','sound','strong','remaining')) and {'timing':'benchmark'}.get(m['group'],m['group'])==n['group']

for k in ['sound','strong']:
 tot=C(v['group']for v in rows if v[k]);names=sorted(f for f,Q in types.items()if all(v[k]for v in Q))
 summary[k]=dict(general=tot['general'],single_law=tot['single_law'],z3_types=len(names));summary[k+'_types']=names;summary[k+'_rows']=tot
for q in rows:q['type_sound']=q['group']=='solver' and q['family']in summary['sound_types']
summary.update(groups=C(q['group']for q in rows),candidate_types=len(types),types_partly_blocked={f:sum(not q['sound']for q in Q) for f,Q in types.items()if len({q['sound']for q in Q})>1},proofs=proofs,overlays=len(patch),whole_type_sound_rows=sum(q['type_sound']for q in rows))
assert not any(v for v in rows if v['strong']and not v['sound']);print({k:v for k,v in summary.items()if not k.endswith('_types')and k!='proofs'},len(types))
if __name__=='__main__':
 assert sys.argv[1:]==['--write'];pq.write_table(pa.Table.from_pylist(rows),b/'tiers.parquet.new',compression='zstd');(b/'tiers.parquet.new').replace(b/'tiers.parquet');summary['ledger']=h(b/'tiers.parquet');(b/'tiers.json.new').write_text(json.dumps(summary,indent=1));(b/'tiers.json.new').replace(b/'tiers.json')
