import wide,votes,tempfile,sys
from pathlib import Path
ops=[];hits=[]
def trial(key,l,t,n,gap,ans,dup=0):
 with tempfile.TemporaryDirectory(dir='.') as p:
  s=wide.Session(Path(p),dict(unit='X',part='national'),None);q=[];s.q=lambda f,c,a,b,op,hit,*args:q.append((f,op,hit))
  for j in list(range(1,n+1))+([dup] if dup else []):
   if j==gap:continue
   s.add(j.to_bytes(16,'big'),'law',l,'a','p'+str(j),t if j==1 else 'ordinary',None,0,[('sec' if l=='en' else 'art')+':'+str(j)],None)
  s.finish();assert [(f,h) for f,o,h in q]==([] if ans==None else [(key,ans)]),(t,q);ops.extend(o for f,o,h in q);hits.extend(h for f,o,h in q)
for l,t in zip(('en','fr','pt','es','pl'),('See section 4 of this Act.', 'Voir article 4 du présent décret.', 'Veja o art. 4º desta lei.', 'El artículo 4 de la presente ley.', 'art. 4 niniejszej ustawy.')):
 for g in [0,4]:trial('home',l,t,6,g,g>0)
 trial('home',l,t,6,0,None,4);trial('home',l,t,2,0,None)
for v in ['a','1']:
 for g in [0,4]:
  t='See '+('paragraph (d)' if v=='a' else 'subsection (4)')+' of this section.'+''.join('\n('+chr(ord(v)+i-1)+') clause.' for i in range(1,7) if i!=g)
  trial('inside','en',t,1,0,g>0);trial('inside','en',t.replace('this','that'),1,0,None)
for t in ['see section 2 of that Act','see section 1 of this Act','see section 3 of this Act as amended','section 4 of this title']:
 trial('home','en',t,6,0,None)
v,st=votes.vote(ops);assert v==hits;print(len(ops),sum(hits),st['cpu'])
