"""Post-selection address and order audit only."""
import gzip,sys
from pathlib import Path as P
sys.path.insert(0,'../tools')
from runmatch1 import *
assert __debug__ and sys.argv[1:] in (['plan'],['stage'],['check'])
phase=sys.argv[1];base=P('/data/lint');root=base/'corpora/belgium-law'
def save(name,b):
 p=P(name)
 if p.exists():assert p.read_bytes()==b,name
 else:
  assert phase!='check'
  with p.open('xb') as f:f.write(b)

def extract(doc,folder,lang,pos,mark):
 assert doc['cc']=='be' and doc['act_id']==folder and doc['lang']==lang
 f=doc['file'];m=re.fullmatch('corpora/belgium-law/'+folder+r'/art-(\d+)\.md',f);assert m
 p=base/f;assert p.resolve().is_relative_to(root.resolve());raw=p.read_bytes()
 assert doc['sha']==H(raw) and doc['start']==0 and doc['end']==len(raw)
 # Audit two implementations of digit boundaries; same operator, not independent readings.
 spans=[g.span() for g in re.finditer(rb'[0-9]+',raw)]
 s=raw.decode('utf8');others=[];j=0
 for digit,g in it.groupby(s,lambda ch:'0'<=ch<='9'):
  part=''.join(g);k=j+len(part)
  if digit:others.append((len(s[:j].encode()),len(s[:k].encode())))
  j=k
 assert spans==others
 offset=len(s[:pos].encode());index,=[k for k,(x,y) in enumerate(spans) if x==offset]
 items=[dict(start=x,end=y,lexeme=raw[x:y].decode('ascii'),sha=H(raw[x:y])) for x,y in spans]
 assert int(items[index]['lexeme'])==mark
 return m[1],tuple(t['lexeme'] for t in items),dict(sha=H(raw),file=f,char=pos,index=index,tokens=items)

rows=json.load(gzip.open('sources.json.gz'))['rows'];result=[];problems={};cnt=C.Counter();tally=C.Counter()
def schedule(a,b):
 a,b=shape(a,b)
 if (a,b) not in problems:
  k,W=cuts(a,b,4);s=stream(a,b,k,W[0]);problems[a,b]=(s,H(s),k,W)
 return problems[a,b][1]
# Positive alternative control against always-unique encoding.
control=schedule('aabb','abab')
for r in rows:
 i=r['id'];a,b=[r['rules'][k][0][0] for k in 'ab'];hit=a!=b
 if r['doc']['act_id']!='constitution':
  assert r['provenance']['src']==r['provenance']['second']=='unlocated'
  result.append(dict(id=i,state='unlocated',hit=hit));cnt['unlocated']+=1;cnt['unlocated_hits']+=hit;continue
 assert r['unit']=='printed integer' and r['provenance']['src']==r['provenance']['second']=='match'
 left,right=map(int,re.findall('character ([0-9]+)',r['scope']))
 u,A,D=extract(r['doc'],'constitution','fr',left,a);v,B,E=extract(r['second'],'verfassung','de',right,b)
 assert u==v and D['index']==E['index'];j=D['index'];cnt['located']+=1
 st=status(A,B);cnt[st]+=1;cnt['located_hits']+=hit;link=None
 if st=='reorder':link=schedule(A,B)
 # Program for full bags (incl repeated tokens), not just marked values.
 pred='different counts';mutants=[]
 for side,X,Y in [('left',A,B),('right',B,A)]:
  T=X[:j]+(str(max(map(int,A+B))+1),)+X[j+1:];obs=status(T,Y);assert obs==pred
  mutants.append([side,pred,obs]);cnt['fresh_detected']+=1;cnt['fresh_clean_controls']+=status(X,Y)!=pred
 # Nearest different token right-side swap away from selected index.
 M=next(((p,q) for p,q in it.combinations(range(len(B)),2) if j not in (p,q) and B[p]!=B[q]),None)
 swap=None
 if M and A==B:
  p,q=M;T=list(B);T[p],T[q]=B[q],B[p];obs=status(A,tuple(T));assert obs=='reorder' and B[j]==T[j]
  swap=[p,q,'reorder',obs];cnt['offsite_hidden']+=1
 result.append(dict(id=i,state=st,article=u,left=D,right=E,hit=hit,problem=link,fresh=mutants,swap=swap))
assert len({q['id'] for q in result})==109
ordered=sorted((h,s,a,b,k,W) for (a,b),(s,h,k,W) in problems.items());assert len(set(h for h,*_ in ordered))==len(ordered)
body=b''.join(s for h,s,*_ in ordered);save('order.smt2',body)
if phase=='plan':print(cnt,H(body),len(problems));quit()
raw=P('order.out').read_bytes();lines=iter(raw.decode().splitlines());proofs={}
for h,s,a,b,k,W in ordered:proofs[h]=replay(a,b,k,W,lines)
assert next(lines,None)==None and proofs[control]['alternative']=='sat'
for r in result:
 if not r.get('problem'):continue
 z=proofs[r['problem']];p=z['solver_witness'];j=r['left']['index'];q=p.index(j)
 assert len(z['models'])==1 and r['hit'] and j!=q
 r['replay']=f"Same ordinal {j} gives {r['left']['tokens'][j]['lexeme']} vs {r['right']['tokens'][j]['lexeme']}. Moving intact runs ({z['minimum']} total), left {j} lands at right {q}; right {j} comes from left {p[j]}. No digit token must change. Not evidence of referent identity."
 tally[z['minimum']]+=1
save('positions.jsonl.gz',gzip.compress(b''.join(map(pack,result)),mtime=0))
save('order.json',pack(dict(stats=cnt,minimum_histogram=tally,solver='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5',stream=H(body),receipt=H(raw),ambiguity_control=control,proofs=proofs)))
print(cnt,tally)
