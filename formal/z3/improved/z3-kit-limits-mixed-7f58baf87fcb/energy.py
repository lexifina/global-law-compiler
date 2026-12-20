"""proofimp-z3-20261217-1740
Supplement: testing sensitivity of a four-entry numeric fixture; not an interpretation.
"""
import sys,json,gzip,re,itertools as I,collections as C
from pathlib import Path as P
sys.path.insert(0,'../tools')
from share_window1 import Cache,wire,H
assert __debug__ and sys.argv[1] in ('stage','emit','check')
def save(f,b):
 p=P(f)
 if p.exists():assert p.read_bytes()==b,f
 else:
  assert sys.argv[1]!='check'
  with p.open('xb') as w:w.write(b)
def document(x,expected,parts):
 b=(P('/data/lint')/x['file']).read_bytes();assert H(b)==x['sha']
 a,z=x['start'],x['end'];piece=b[a:z];assert H(piece)==expected
 lines=piece.splitlines(keepends=True);out=[]
 for title,i,j in parts:
  u=a+len(b''.join(lines[:i-1]));v=a+len(b''.join(lines[:j]));t=b[u:v]
  assert t and t==b''.join(lines[i-1:j])
  out.append(dict(label=title,begin=u,end=v,sha=H(t),quote=t.decode()))
 return dict(held=x,piece=expected,spans=out)
rows=json.load(gzip.open('sources.json.gz'))['rows'];r,=[x for x in rows if x['unit']=='TJ consumed 2023'];q=r['question']
assert q['doc']['file']=='corpora/malta-law/ln/2026/295.md' and q['second']['file']=='intl/corpora/eu-legislation/instruments/32023L1791.md'
anchors=[document(q['doc'],'93c62583ebfeabb2119a88a5dc08af9bf3441d66c56ae6d98ed929b8fc696470',[
 ('1(2)',18,22),('2 mean',31,37),('2 enterprise',72,88),('4(1)',162,172),('4(2)',173,176),('4(3)',177,182),('4(4)',183,189),('4(5)',190,198),('13',489,494),('14(1)',503,515)]),
 document(q['second'],'81ee3cc75b3f452f9762f5d3924b66fcde6f66d22b8abfb8408eb435d6c18190',[
 ('11(1)',3,3),('11(2) threshold',5,5),('11(2) timing',9,9),('11(10)',29,29),('11(11)',30,30)])]
assert 'exceeds ten terajoules (10 TJ)' in anchors[0]['spans'][3]['quote'] and 'higher than 10 TJ' in anchors[1]['spans'][1]['quote']
assert '9,x,10,13' in q['scope'] and q['domain']==[0,40] and q['rules']['mode']==q['twin']['rules']['mode']=='either'
save('anchors.json',wire(dict(id=r['id'],role='single-reader excerpts; no applicability or independent binding',edition=q['edition'],documents=anchors))+b'\n')
# Software mutant family: unordered pairs of eight comparisons; the diagonal always returns false.
programs=[(0,0)]+list(I.combinations(range(8),2));idx=programs.index
reference=idx((0,6));fault=idx((5,6));historic=idx((0,7))
def sig(h):
 cmp=[op(sum(h[:j]+h[j+1:]),30) for j in range(4) for op in (int.__gt__,int.__ge__)]
 return ''.join('1' if cmp[i]!=cmp[j] else '0' for i,j in programs)
def fixture(x):return (9,x,10,13)
axis=list(map(fixture,range(41)));worked=[fixture(x) for x,y in r['worked']];assert worked==[axis[7],axis[10]]
def stated(h,rule):return int(sum(any(a<=h[1]<=b for a,b in rule[k]) for k in 'ab')==1)
for h in axis:
 s=sig(h);assert int(s[reference])==stated(h,q['rules'])==int(s[fault]);assert int(s[historic])==stated(h,q['twin']['rules'])
# Lexicographic minimum (#extra probes, then max L1 distance to nearest supplied history).
# An equality class of n candidates needs at least ceil(log2(n)) additional bits.
def groups(X):
 d=C.defaultdict(list)
 for i,bits in enumerate(zip(*map(sig,X))):d[''.join(bits)].append(i)
 return dict(d)
def search(X):
 g=groups(X);k=(max(map(len,g.values()))-1).bit_length()
 hidden=[ij for c in g.values() for ij in I.combinations(c,2)]
 masks={};counts=[]
 for radius in range(1,5):
  for move in I.product(range(-radius,radius+1),repeat=4):
   if sum(map(abs,move))!=radius:continue
   for a in X:
    h=tuple(x+y for x,y in zip(a,move))
    if min(h)<0:continue
    s=sig(h);key=frozenset(i for i,(j,l) in enumerate(hidden) if s[j]!=s[l]);masks.setdefault(key,h)
  counts.append(len(masks))
  for ms in I.combinations(masks,k):
   if len(set.union(set(),*ms))!=len(hidden):continue
   W=[masks[m] for m in ms];assert len(groups(X+W))==len(programs)
   repair=[]
   for n,h in enumerate(W):
    alt=X+W[:n]+W[n+1:];u,v=next((i,j) for i,j in hidden if all(sig(t)[i]==sig(t)[j] for t in alt))
    bits=sig(h);assert bits[u]!=bits[v]
    repair.append(dict(history=h,answers=bits,omit_collision=[u,v]))
   return dict(aliases=g,hidden=len(hidden),bits=k,radius=radius,mask_counts=counts,extra=repair)
 raise ValueError('no upper bound established')
# SMT uses all four entries minus one and compares independently of the search masks.
# Compress pairs: an XOR difference depends only on the parity of each test's multiplicity.
def op(f,terms):
 terms=list(terms);assert terms
 if len(terms)==1:return terms[0]
 return '('+f+' '+' '.join(terms)+')'
def both(ts):return op('and',ts)
def either(ts):return op('or',ts)
def total(ts):return op('+',ts)
def dist(x,y):return f'(ite (< {x} {y}) (- {y} {x}) (- {x} {y}))'
def near(a,X,d):
 def within(g):return f'(<= {total(g)} {d})'
 if X==axis:return within([dist(a[i],axis[0][i]) for i in [0,2,3]]+[f'(ite (> {a[1]} 40) (- {a[1]} 40) 0)'])
 return either(within([dist(x,y) for x,y in zip(a,p)]) for p in X)
def cmp(a,i):return '(%s (- %s %s) 30)'%('>' if i%2==0 else '>=',total(a),a[i//2])
def code(p,q):return tuple(sorted(x for x,n in C.Counter(programs[p]+programs[q]).items() if n%2))
def split(a,code):
 assert len(code) in [2,4];return op('xor',[cmp(a,i) for i in code])
def cert(key,X):
 R=search(X);k=R['bits'];d=R['radius'];g=R['aliases'];W=[row['history'] for row in R['extra']]
 assert [len(g),k,d]==([4,4,3] if X==worked else [16,2,2]);assert max(map(len,g.values()))>2**(k-1)
 a=[['h%d%d'%(i,j) for j in range(4)] for i in range(k)]
 V=sum(a,[]);B=[f'(>= {x} 0)' for x in V];pin=[f'(= {x} {y})' for x,y in zip(V,sum(map(list,W),[]),strict=True)]
 CODES=sorted({code(p,q) for c in g.values() for p,q in I.combinations(c,2)})
 # Four-year histories are unbounded nonnegative integers. Distances constrain only the radius tests.
 goals=[either(split(v,c) for v in a) for c in CODES]
 tests=[('background',[],'sat'),('separate',goals,'sat'),('plain optimum',pin+goals+[near(v,X,d) for v in a],'sat'),
        ('smaller max distance',goals+[near(v,X,d-1) for v in a],'unsat')]
 for i,v in enumerate(a):
  # Replace a necessary probe with a duplicate. No arbitrary replacement can suffice in k-1 slots.
  tests.append(('repeat for '+str(i),goals+pin[:4*i]+pin[4*i+4:]+[f'(= {x} {y})' for x,y in zip(v,W[i-1])],'unsat'))
 db.section(key,'Int',V,B,tests);return R
db=Cache();res={'worked':cert('worked',worked),'axis':cert('axis',axis)}
# Confirm the double error collides even for all integer x >= 0, independently of supplied upper bound.
a=['y0','y1','y2','y3'];codeA=code(reference,fault);bg=[f'(>= {x} 0)' for x in a];delta=split(a,codeA)
locks=[f'(= {a[i]} {fixture(0)[i]})' for i in [0,2,3]]
W=[9,7,11,13];assert sig(W)[reference]!=sig(W)[fault]
db.section('alias','Int',a,bg,[('axis feasible',locks,'sat'),('axis difference',locks+[delta],'unsat'),
 ('free difference',[delta],'sat'),('one change',[delta]+[f'(= {x} {y})' for x,y in zip(a,W)],'sat'),
 ('shorter',[delta,near(a,worked,0)],'unsat'),('clean symmetry',[op('xor',[cmp(a,0),cmp(a,6),cmp(a,6),cmp(a,0)])],'unsat')])
save('energy.smt2',db.data.encode());print(H(db.data.encode()),len(db.db),'queries')
if sys.argv[1]=='emit':
 for k,v in res.items():print(k,v['hidden'],v['bits'],v['radius'],[w['history'] for w in v['extra']]);
 sys.exit()
out=P('energy.out').read_bytes();assert out==db.answers(),out
save('energy.json',wire(dict(programs=programs,id=r['id'],reference=reference,double_error=fault,historical=historic,plans=res,cache=db.db,stream=H(db.data.encode()),receipt=H(out),backend=json.load(open('solver-cache.json'))[0]['z3_4_15_4']))+b'\n')
print('energy',C.Counter(out.splitlines()))
