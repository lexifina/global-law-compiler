from common import *
import gzip,pickle
with gzip.open('../waves/w08/bank.gz','rb') as f:u,b,m,g,s,docs=pickle.load(f)
# Word flank index only, remove document text. Require frequent matches and short function words.
o={};extra={}
for k,v in g.items():
 w=k[-1];keep=s.get(k[:-1],[0,0,0])[2]
 if w not in 'the to of a by for in is be on from with at under as an has have been shall which le la du de des dans au une un à pour en del el da los las para que das der den die von auf zu für di il per da o do na em'.split() or w in k[1:3] or u[w]<350 or keep>1 or v[2]<5*(1+keep):continue
 o.setdefault(' '.join(k[:-1]),[]).append([w,v[2],[(docs[j]['cc'],docs[j]['lang'],j) for j in v[:2] if j!=None]])
print(len(o),len(docs));put('deps/pairs.json',o)
