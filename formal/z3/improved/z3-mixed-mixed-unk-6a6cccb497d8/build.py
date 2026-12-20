"""proofimp-z3-20261217-1220. No scorer calls other than lookup."""
from attack import *
from collections import Counter,defaultdict
import os
job='proofimp-z3-20261217-1220';g='z3-mixed-mixed-unk-6a6cccb497d8'
lock=P('../../LOCKS')/(g+'.lock');manifest=P('manifest.jsonl')
assert __debug__ and P.cwd().name==g and sys.argv[1:] in (['dry'],['stage'],['finish'],['check'])
mode=sys.argv[1]
def owned():
 assert lock.read_text()==job+' 2026-12-17T12:20:43Z\n' and not os.path.lexists(manifest)

def save(name,data):
 if mode=='dry':return
 p=P(name)
 if mode=='stage':
  owned()
  with p.open('xb') as v:v.write(data)
 assert p.read_bytes()==data,name

def related(i,f,args,rows):
 if f=='future':return [j for j in rows if j!=i and rows[j]['statement']==rows[i]['statement']]
 if f not in ['sum','equal']:return []
 other='sum' if f=='equal' else 'equal';j=i.replace(f,other)
 if j not in rows:return []
 pair={k:R.wave(rows[m]) for k,m in [(f,i),(other,j)]}
 ps,target=pair['sum']['args'];x,b=pair['equal']['args']
 assert pair['equal']['query']==pair['sum']['query'] and sum(ps)==b and x==target
 return [j]

def panel(o):
 db=Cache();ex=dict(examples());ws=wave_sources();rows={a['id']:a for q,a,u,l in o}
 evidence=[];panels={};controls={};usage=defaultdict(list)
 for q,a,u,l in o:
  i=q['id'];f=q['family'].split(':')[1];e=json.loads(a['evidence']);args=u['args']
  fixture=reconcile(ex,ws,i,f,u,e);loc=held(i,l,fixture)
  d=diagnose(f,args,e,u['query']=='sat');twins=control(q,a,args,rows)
  proj=project(db,i,f,args);name=f+(':'+str(len(args[0])) if f=='sum' else ':'+fixture['direction'] if f=='real' else '')
  assert panels.setdefault(name,proj)==proj;usage[name].append(i)
  rec=dict(id=i,family=q['family'],source=fixture,partial=loc,plain=u,projection=name,attacks=d,twins=twins,related=related(i,f,args,rows))
  if fixture.get('topics',[''])[0]=='vote':
   lo,hi=F(args[0]),F(args[-1]);key=f'{lo}..{hi}'
   rec['diagnostic_only']=key;usage[key].append(i)
   result=dict(population=window(db,i,lo,hi),all_vote=strict_min(db,i,lo,hi))
   assert controls.setdefault(key,result)==result
  evidence.append(rec)
 return db,evidence,dict(projections=panels,sensitivity=controls,consumers=usage)

def manifest_row(q,z):
 i=q['id'];f=q['family'].split(':')[1];why=reasons[f]
 if z['partial'] and 'shares' in z['partial'] and z['partial']['shares'][0]['preceded_by_more_than']:
  why+=' Located lower phrase says more than half; the screening tie does not clear that guard.'
 return dict(original_id=i,new_id=None,status='retired_plain',quality_version=q['version'],original_codes=q['original'],
  Q_before=q['q'],Q_after=q['q'],excellent_before=q['excellent'],excellent_after=q['excellent'],points=q['points'],
  gates={k:q[k] for k in ('verified','failed','strength','remaining')},evidence=q['evidence'],
  change='Retire; use repair/route4.py:fixed on statement only. No new scored ID.',why=why,
  diagnostic='attacks.jsonl#'+i,attack_sha256=H(wire(z)),review='REVIEW.md#'+f)

def lines(rows):return b''.join(wire(x)+b'\n' for x in rows)
o=list(official());db,attacks,info=panel(o);assert len(attacks)==len(set(ids))==76
m=lines(manifest_row(q,z) for (q,a,u,l),z in zip(o,attacks,strict=True));assert len(db.db)>0
ans=db.answers();summary=dict(items=len(ids),statements=dict(Counter(q['family'] for q,*_ in o)),answers=Counter(u['query'] for q,a,u,l in o),
 uses={k:len(v) for k,v in info['consumers'].items()},checks=len(db.db),calls=sum(len(z['users']) for z in db.db.values()),
 predicted=Counter(ans.decode().splitlines()),unique_refs=len({r['file'] for q,a,u,l in o if l for r in l.get('refs',[])}),
 located=Counter(l.get('kind','unresolved') for q,a,u,l in o if l),slice_count=sum(len(xs) for q,a,u,l in o if l for xs in l.get('spans',[])),
 manifest_sha256=H(m),panel_sha256=H(db.data.encode()),expected_sha256=H(ans))
for p,data in [('attacks.jsonl',lines(attacks)),('panel.smt2',db.data.encode()),('cache.json',wire(db.db)),('projections.json',wire(info)),('summary.json',wire(summary))]:save(p,data)
if mode in ('finish','check'):
 assert P('panel.out').read_bytes()==ans
 if mode=='finish':
  owned();p=P('manifest.new');p.open('xb').write(m);assert p.read_bytes()==m;owned();os.link(p,manifest);p.unlink()
 assert manifest.read_bytes()==m
print(mode,json.dumps(summary))
