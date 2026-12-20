# proof-id: pf-77fa03efda12
from z3 import *
from wll_z3 import compare_readings_memo as compare_readings
import sys,json,hashlib
for r in json.load(open('lu-source.json')):
 assert hashlib.sha256(r['text'].encode()).hexdigest()==r['sha'] and r['start']>=0
rs=json.load(open('lu-source.json'))
assert 'les membres de la communauté domestique peuvent être pleins propriétaires ou usufruitiers jusqu’à un tiers d’un seul autre logement' in rs[0]['text']
assert '4° les membres de la communauté domestique n’ont aucun autre logement au Grand-Duché de Luxembourg ou à l’étranger' in rs[1]['text']
seed=int(sys.argv[1]);set_param('smt.random_seed',seed)
X=Ints('denominator total largest');D,T,M=X
# All finite households of rational title shares in the same other house.
# Realization: M plus T-M holders of 1, outsider D-T; zero owners if T=0.
dom=[D>=1,T>=0,T<=D,M>=0,M<=T,(M==0)==(T==0)]
for test in ['live','at_most_one_holder','delete_permission']:
 d=dom+([M==T] if test=='at_most_one_holder' else [])
 strict,loose=(T==0,M==0) if test=='delete_permission' else (3*T<=D,3*M<=D)
 a=compare_readings(strict,loose,d,X,X,seed,'z3s-rd004-190510','LUa554.2.2.8.4:'+test,use_memo=seed==17)
 print(seed,test,a);assert not a['empty_strict'] and not a['empty_loose'] and a['strict_only'][0]=='unsat'
 if test=='live':assert a['loose_only']==('sat',dict(denominator='3',total='2',largest='1'))
 else:assert a['equivalent']
