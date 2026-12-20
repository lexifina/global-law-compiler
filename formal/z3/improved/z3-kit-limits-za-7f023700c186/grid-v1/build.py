"""proofimp-z3-20261217-2050"""
from pathlib import Path as P
import json,gzip,sys,collections
if not __debug__ or sys.argv[1:] not in (['stage'],['check']):raise SystemExit('use -B build.py check without optimization')
sys.path[0:0]=['../../tools','../../../../../kit']
import grid_limits1 as G
from grid_limits1 import H,wire
job='proofimp-z3-20261217-2050'; group='z3-kit-limits-za-7f023700c186'
assert H(P('../manifest.jsonl').read_bytes())=='d7150d3be97c6aecfc209d345844ca4d429dae54cbd73a7909caa9bdebe3f5bb'
assert H(P('../SHA256SUMS').read_bytes())=='0e51a05ba6cfe347b4bf282b3b3531732b23f3043b9dcb4384737bb58efb952b'
assert H(P('../ids').read_bytes())=='7f023700c186485b9bdb8384d6f4a0e58859847df89a3d6a957b9c191c6d2390'
D=G.theory();assert D.data.encode()==P('grid.smt2').read_bytes() and D.answers()==P('grid.out').read_bytes()
for v,answer in zip(D.db.values(),D.answers().decode().splitlines(),strict=True):v['observed']=answer

def save(name,blob):
 if sys.argv[1]=='stage':
  with open(name,'xb') as f:f.write(blob)
 else:assert P(name).read_bytes()==blob,name

def lines(name):return list(map(json.loads,P('../'+name+'.jsonl').read_bytes().splitlines()))
def source(name):return json.load(gzip.open('../'+name+'.json.gz'))
def tiers(r,p):
 l,h,*z=p['args'];assert G.rules(*z)==r['rules'] and z[0]==z[1] and z[2]==z[3]
 assert l<=min(z)<=max(z)<=h and p['hit']==(z[0]!=z[2])
 t=[v for side in 'ab' for v in r['twin']['rules'][side][0]];assert G.rules(*t)==r['twin']['rules']
 syn=[p['synthetic'][k] for k in ('clean','planted','hidden')]
 free=[w for v in nec[p['key']]['tests'].values() for w in [v['changed_table'],*v['outcomes'].values()] if w]
 return {k:{(l,h,*w) for w in ws} for k,ws in dict(printed=[z],twin=[t],synthetic=syn,release=free).items()}

ids=P('../ids').read_text().splitlines();assert len(set(ids))==len(ids)==391
nec=source('necessity');manifest=[];evidence={};panels=collections.defaultdict(set);counts=collections.Counter()
for i,r,p,m,a in zip(ids,source('sources')['rows'],lines('plain'),lines('manifest'),lines('reviews'),strict=True):
 assert i==r['id']==p['id']==m['original_id']==a['id'] and m['group']==group and m['cc']=='za'
 assert m['new_id'] is None and m['status']=='retired' and m['before_q']==m['after_q']==0
 assert not m['excellent_before'] and not m['excellent_after'] and m['gates']['failed'] and m['points']
 assert m['review_sha']==H(wire(a)+bytes([10])) and m['plain_sha']==H(wire(p)+bytes([10])) and p['key']==m['plain_key']
 assert set(a['defects'])=={'L%03d'%j for j in range(1,20)} and len(a['angles'])==5
 assert {'L014','L017'}<=set(m['remaining']);counts[m['unit']+' '+str(p['hit'])]+=1
 T=tiers(r,p);entry={}
 for k,ps in T.items():
  panels[k].update(ps);entry[k]=dict(inputs=sorted(ps),**G.merge(ps))
 key=H(wire(entry));evidence[key]=entry
 m.update(cycle=2,run=job,source_dir='../',angles=a['angles'],grid_key=key,
          change=m['change']+'; replay coverage tested on printed, twin, synthetic and release witnesses (software only)')
 manifest.append(wire(m)+b'\n')
allcases=set.union(*panels.values());out=G.cards(allcases);controls=G.examples()
summary=lambda d:{k:d[k] for k in ('boxes','ticks','seen')}
info=dict(ids=len(ids),profiles=len(evidence),plain_keys=len(nec),units=counts,queries=len(D.db),
          tiers={k:summary(G.merge(s)) for k,s in panels.items()},before=summary(out['before']),after=summary(out['after']),
          supplements=len(out['seeds']),mutants=len(out['flips']),examples=controls)
save('cache.json',wire(D.db)+b'\n');save('coverage.json',wire(out)+b'\n');save('counts.json',wire(info)+b'\n')
save('panels.json.gz',gzip.compress(wire(evidence)+b'\n',mtime=0));save('manifest.jsonl',b''.join(manifest));print(wire(info).decode())
