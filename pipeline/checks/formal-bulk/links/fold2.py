"""Reconcile endpoint diagnostics with remote V3 receipts, by unit, country and language."""
from pathlib import Path
from collections import Counter as C,defaultdict as dd
import hashlib,json,sys,gzip,re
sha=lambda x:hashlib.sha256(x).hexdigest();rd=lambda p:Path(p).read_bytes();D=lambda p:json.loads(rd(p))
code=sha(rd('ledger2.py'));keys=rd('keys.json');assert keys==rd('../broad/blind/keys.json');v='f7c412d75b1cc1ce741efd8775a6'
allin=len(sys.argv)==1
T=C();status=C();L=dd(C);A=dd(C);S=set();seals={};cpu=0;M={};no=[]
for i in range(78):
 b='b%03d'%i;path=Path('part2/'+b+'.json.gz')
 if not allin and not path.exists():continue
 p=rd('../snapshot/'+b+'.json');z=json.loads(gzip.decompress(path.read_bytes()));assert z['b']==b and z['pin']==sha(p+keys) and z['version']==v and z['code']==code and re.fullmatch('[a-f0-9]{64}',z['seal'])
 seals[b]=[sha(path.read_bytes()),z['seal']];cpu+=z['cpu'];status.update(z['status']);assert not M.keys()&z['dev'].keys();M.update(z['dev'])
 ix=D('../broad/index/'+b+'.json');r=D('../broad/roll/'+b+'.json');assert r['stamp']==ix['status'][1]
 ref={(x['part'],x['unit']):x for x in r['rows']};idx={(a,b):(c,h) for a,b,c,_,_,h in ix['units']};assert len(ref)==len(idx)==len(z['unit'])==len(r['rows'])==len(ix['units'])==len(json.loads(p))
 plan=dd(C);y=C()
 for (cc,pt,u,t),w in zip(z['unit'],json.loads(p)):
  k=(pt,u);assert k not in S;S.add(k);d=ref[k];assert (cc,w['sig'])==idx[k] and d['version']==v and all(d[a]==w[a] for a in ('sig','part','unit','cc','batch','levels'))
  f=d['formal']['facts'];e=d['formal']['abstain'];t=C(t)
  for s,n in zip('provisions imports exact spans positive scored'.split(),'provision import link unique_span indexed_prov live_edge'.split()):assert t[s]==f.get(n,0)
  assert t['units']==1 and t['units_no_index']==int(not d['citation']) and t['additional']==e.get('span_conflict',0) and t['initial_rows']==e.get('initial',0) and t['duplicates']==e.get('duplicate',0)
  assert sum(a for n,a in t.items() if n.startswith('prov_'))==t['indexed_any']<=t['provisions'] and sum(a for n,a in t.items() if n.startswith('span_'))==t['spans']
  plan[cc].update(t);y.update(t)
  if d['citation'] and d['citation'][0]<0:no.append([cc,pt,u,t['provisions']]);assert not t['exact']
 assert plan==z['cc'];T.update(y)
 for c,x in plan.items():A[c].update(x)
 for l,x in z['lang'].items():L[l].update(x)
 for n,a in y.items():
  if n.startswith(('prov_','span_')):assert a==sum(x.get(n,0) for x in z['lang'].values())
assert sum(status.values())==T['spans'];assert T['span_live']==T['scored'];assert T['positive']<=T['indexed_any']
print(len(seals),len(S),len(A),len(M),round(cpu,3),len(no),sum(x[-1] for x in no),len(L))
if not allin:sys.exit()
assert (len(seals),len(S),len(A),len(no),sum(x[-1] for x in no))==(78,26724,227,6,22649)
expected=dict(units_no_index=765,without_index=758729,imports=176077027,duplicates=12144022,exact=163933005,spans=161525716,additional=2407289,initial_rows=8942944,positive=22793040,scored=15024496,prov_live=6619075,provisions=49196673)
for n,a in expected.items():assert T[n]==a,(n,T[n],a)
Z=C();P=C()
for k,n in status.items():
 c,p,r=k.split('|');(Z if p=='zero' else P)[c]+=n
assert sum(Z.values())<=T['initial_rows'];print(T);print('zero',Z,'pos',P)
from ledger2 import order
note='V3 exact imported spans (including offset zero), nonunique classifications counted once as conflict. Provision bins disjoint by priority order, not incidence. Marker is narrow surface syntax only. Language frame excludes units with zero exact imports. Missing and drift indexes abstain. Not new checks.'
for n,x in [('tally',dict(version=v,ledger=code,keys=sha(keys),plans=seals,cpu=round(cpu,4),totals=T,countries=A,languages=L,zero=Z,positive=P,priority=order,status=status,drift=no,note=note)),('sample',M)]:
 h=Path(n+'.json');tmp=h.with_suffix('.new');tmp.write_text(json.dumps(x,sort_keys=True));tmp.replace(h);print(n,sha(rd(h)))
