import re,hashlib,collections
H=lambda b:hashlib.sha256(b).hexdigest()
org=re.compile(r'\b((?:Department|Office|Authority|Board|Bureau|National|Philippine|Ministerio|Instituto|Consejo|Comisión|Superintendencia|Organismo|Agencia|Secretaría|Autoridad)(?:\s+(?:[A-ZÁÍÓÚÉÑ][a-zñáéíóú]+|de|of|for|del|la|the|and|y|los|para)){2,10})\s*\(([A-Z]{3,8})\)')
def signals(t):
 d=collections.defaultdict(list)
 for m in org.finditer(t):d[m[2]].append(m[0])
 for key,l in d.items():
  freq=collections.Counter(l)
  if len(freq)!=2:continue
  (usual,n),(odd,m)=freq.most_common()
  if n<2 or m!=1:continue
  u=usual.split();v=odd.split();diff=[(a,b) for a,b in zip(u,v) if a!=b]
  if len(u)==len(v) and len(diff)==1 and all(w in {'para','de','del','of','for'} for w in diff[0]):yield key,odd
