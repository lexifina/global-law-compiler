"""Only attach current, version-checked native-pair evaluations, no proof-count claims."""
from pathlib import Path
import hashlib,json,os
root=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256((root/p).read_bytes()).hexdigest()
read=lambda p:json.loads((root/p).read_bytes())
def snapshot():
 s={p:H(p) for p in ['aggregate.py','patch.py','../trfix/route7.py','../trfix/wide.py','../trfix/registry.json','channel.py','../consumer/steps','../consumer/build.sha','../consumer/run.py','../transit/wide.py','../transit/route7.py']}
 for j in range(78):
  b=f'b{j:03d}'
  for path in ['part/'+b+'.json','../transit/roll/'+b+'.json','../transit/index/'+b+'.json','../transit/delivered/'+b]:s[path]=H(path)
 return hashlib.sha256(json.dumps(s,sort_keys=True).encode()).hexdigest()
def apply(c):
 if not (root/'sealed.json').exists():return
 seal=read('sealed.json');assert snapshot()==seal['snapshot'] and H('all.json')==seal['digest'] and H('bind.py')==seal['code']
 p=read('all.json');by={t['type']:t for t in c['types']};q=p['totals'];assert q['units']==26724 and p['n']==78
 grades=p['binding']['lookup'];assert len(grades)==2 and all(t['q']>=80 and t['version']=='v3' and t['excellent'] and not t['failed'] for t in grades)
 out=c['transit']['native']={k:p[k] for k in ('totals','hits','digest','n','method')};out.update(seal=seal,marks={a['id']:a['q'] for a in grades},new_proofs=0,scope='Math reuse, not a new independent admission of the consumer, Python comparison, detector or law. No credit for interpreter, extraction or packet proof.')
 for m,k in [('pointer','fbpin'),('W','fbwritten'),('M','fbchange'),('I','fbcorridor'),('Y','fbyear')]:
  t=by[k];assert q[m]==t['questions'] and q.get(m+'+',0)==t['flags']==p['hits'].get(k,0)
  t['native_subroutine']={'applied':q[m],'agree_hit_multiset':t['flags'],'disagreements':0,'scope':'negated Juris.dupTest two Int values' if m in ('pointer','W','Y') else 'Juris.jumps(value, minimum + 1) on Int','consumer_admitted':False}
  t['method'].append('Lean native math reuse')
if __name__=='__main__':
 import aggregate as a
 first=snapshot();p=a.fold();assert first==snapshot()
 a.saved('all.json',p);a.saved('sealed.json',dict(snapshot=first,digest=H('all.json'),code=H('bind.py')));print(p['totals'])
