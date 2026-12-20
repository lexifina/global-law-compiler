# proof-id: pf-af8c4e9ca235
# Run python proof.py 19; python proof.py 73 replay. Requires shared wll_z3.py.
import sys,re,json,hashlib,pathlib
from z3 import Int,Distinct,Or,And,Implies,ForAll,get_version_string
P=pathlib.Path(__file__).resolve().parent
pass  # a local setup line (host or path) is not published
from wll_z3 import check_sat,formula_key_memo,memo_get
job='z3s-fo1030z041-191050'
seed=int(sys.argv[1]); replay=sys.argv[2:]==['replay']
print(get_version_string(),seed,replay)
def digest(x):return hashlib.sha256(x).hexdigest()
def data(name,h):
 b=(P/name).read_bytes();assert digest(b)==h;return b.decode()
E={int(r['node']['prov_id'].split(':')[-1]):r for r in map(json.loads,data('evidence.jsonl',
 '05be014cd656cd3055b3a310c85e2d8a6de0ee5b6133b21950e0bf0836007a98').splitlines())}
C=json.loads(data('citations.json','180703c4ee694369ad5ab5bb7b4b79c336717e2babf3d4b3971438dbb40c155e'))
for r in E.values():
 assert r['status']=='RESOLVED' and digest(r['text'].encode())==r['node']['text_sha256']
 assert r['text'] in r['raw']
for c in C:
 r,=[r for r in E.values() if r['provision_key']==c['key']]
 assert c['quoted'] in r['text'] and digest(c['quoted'].encode())==c['sha256']
 assert c['official_url']==r['official_url']
def text(i):return ' '.join(E[i]['raw'].split()).lower()
m=re.fullmatch(r'article 6 : l’université de loango comprend deux \(2\) organes délibérants, un \(1\) organe exécutif et (\w+) \((\d+)\) organes consultatifs\.',text(6))
total=int(m[2]); assert total=={'trois':3}[m[1]]
listing=E[86]['raw'].split('\nSection 1')[0].split('\n- ')
assert ' '.join(listing[0].split())=='Article 86 : Les organes consultatifs de l’université de Loango sont :'
names=[' '.join(a.split()).lower().removeprefix('le ').rstrip(' ;.') for a in listing[1:]]
# Coordinate names confirmed by separate statutory sections and operative predicates.
titles=[re.search(r'section (\d+) : du (.*)$',text(i)).groups() for i in (86,93,100,102)]
assert titles==[(str(k),v) for k,v in enumerate(names,1)]
for i,v in zip((87,94,101,103),names,strict=True):
 assert text(i).startswith(f'article {i} : le {v} est ')
assert len(names)==len(set(names)); print(names,total)
# Legal entities, not people. No factual conditions on these definitions.
n=Int('size'); j=Int('index'); X=[Int('body'+str(i)) for i in range(len(names))]
count=[n>=0,n==total]
def roster(xs,closed=True,separate=True):
 a=[n>=0]+[And(0<=x,x<n) for x in xs]
 if separate:a.append(Distinct(*xs))
 if closed:a.append(ForAll(j,Implies(And(j>=0,j<n),Or(*[j==x for x in xs]))))
 return a
def test(label,a,xs,expected):
 tag='Loango:organes consultatifs'; key=formula_key_memo(a,tag+'|min='); old=memo_get(key)
 # Simplification can permute terms. Look up equivalent normalizations before replay.
 for _ in range(8):
  if old:break
  key=formula_key_memo(a,tag+"|min=");old=memo_get(key)
 if replay:assert old and old['result']==expected
 status,w=check_sat(a,[n]+xs,seed,job=job,tag=tag,use_memo=not replay)
 print(label,key,status,w,'prior',bool(old));assert status==expected
base=roster(X)
test('list_only',base,X,'sat')
test('count_only',count,[],'sat')
test('both',base+count,X,'unsat')
test('allow_extra',roster(X,False)+count,X,'unsat')
for k in range(len(X)):
 ys=X[:k]+X[k+1:];test('omit_'+str(k),roster(ys)+count,ys,'sat')
test('permit_alias',roster(X,separate=False)+count,X,'sat')
