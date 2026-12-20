from panel import *
import difflib
pairs={identifier(p):p for p in links.pairs('language')}
with open('read.tsv','w') as f:
 for j,h in enumerate(json.load(open('cards.json'))[:100]):
  p=pairs[h['i']];assert allowed(p)=='ok';r=[str(j),h['cc'],h['l'],str(h['score']),str(h['sizes'])];changes=h['changes'];z=changes[0]
  for k,d in enumerate(refs(p)):
   s=links.source(d);ts=base.tokens(s);a=z[k+1];v=z[k+3];x=ts[a].a if a<len(ts) else len(s);y=ts[min(a+len(v),len(ts))-1].b if v else x
   clip=lambda t:' '.join(t.split())
   r.append(clip(s[max(0,x-58):x])+'['+clip(s[x:y][:82])+('...' if y-x>82 else '')+']'+clip(s[y:y+58]))
  print(*r,len(changes),sep='\t',file=f)
