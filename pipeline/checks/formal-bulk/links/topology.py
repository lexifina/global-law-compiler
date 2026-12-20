"""Measure the structural limit of same-act recovery by aliases between distinct eligible rows."""
import gzip,json,hashlib,time
from collections import Counter as C, defaultdict
from pathlib import Path
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();D=lambda p:json.loads(Path(p).read_bytes());clock=time.process_time()
frame=D('../anchor/scope.json');t=D('tally.json');assert frame['status']=='complete' and sha('tally.json')=='1eecfdf97be8ad15b6b932e2b4cc3108ac59de80ee6d84d70816a38e7eca8eea'
by=defaultdict(C);tot=C();stamp=hashlib.sha256();part={'national':'n','nat2':'2','sub':'s','local':'l','intl':'i'}
for b,(pin,_) in t['plans'].items():
 p=Path('part2/'+b+'.json.gz');assert sha(p)==pin;z=json.load(gzip.open(p));f=Path('../anchor/frame/'+b+'.units.gz');stamp.update(bytes.fromhex(sha(f)));stamp.update(bytes.fromhex(pin));sig={(x['part'],x['unit']):x['sig'] for x in D('../snapshot/'+b+'.json')};units={u:(c,s,a,y,n) for c,u,s,a,y,n,k,e in map(json.loads,gzip.open(f))};assert len(sig)==len(units)==len(z['unit'])
 for c,lev,u,v in z['unit']:
  cc,s,a,y,n=units.pop(part[lev]+':'+u);assert (c,sig.pop((lev,u)),v['provisions'])==(cc,s,n) and 0<=y<=a and y<=n
  m=v.get('span_unresolved_local',0);k=C(units=1,screened=n,active=y,unresolved=m)
  if n==y and n:k.update(single_units=1,single_rows=n,structural=m)
  if n==0:assert not m
  by[c].update(k);tot.update(k)
assert len(by)==227 and tot['screened']==49196673 and tot['active']==6285770 and tot['units']==26724
for c,v in by.items():assert v['unresolved']==t['countries'][c].get('span_unresolved_local',0)
print(tot,by['jp']);print(sorted([(v['structural'],c) for c,v in by.items()],reverse=True)[:8]);print(sorted([(v['unresolved']-v['structural'],c) for c,v in by.items()],reverse=True)[:8])
x=dict(cpu=round(time.process_time()-clock,3),inputs=stamp.hexdigest(),code=sha(__file__),totals=tot,countries=by,scope='Structural lower bound only. In nonempty units where screened rows equal acts with rows, every active act has just one screened row. Same-act unresolved positive spans there cannot resolve to a distinct screened row of the same act in that unit. Not an estimate of legal errors or of all embedded references; a within-row check can still work.')
Path('topology.new').write_text(json.dumps(x,sort_keys=True)+'\n');Path('topology.new').replace('topology.json');print(sha('topology.json'))
