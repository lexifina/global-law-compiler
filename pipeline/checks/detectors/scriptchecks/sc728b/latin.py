import re,sys,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
a='a-zàèéìòùáíóúñüâêôãõç'
triple=re.compile(r'\b['+a+r']*([bcdfglmnprstz])\1\1['+a+r']*\b')
phrase=re.compile(r'(?<= )((?:di|il|la|le|del|della|ai|per|nel|in|a|con|si|che|alla|dei|degli|non|sono|da|dalla|entro|sulla|nei|al|sensi) [a-zàèéìòù]+) \1(?= )')
def matches(t,l):
 for m in triple.finditer(t):
  if 5<=len(m[0])<=25 and t.count(m[0])==1 and not re.search(r'([a-z])\1{3}',m[0]) and len(set(m[0]))>=3:yield *m.span(),0
 if l=='it':
  for m in phrase.finditer(t):
   if t.count(m[0])==1:yield *m.span(),2
if __name__=='__main__':
 counts=collections.Counter();hits=[]
 for p in sys.argv[1:]:
  for line in gzip.open(p):
   u,commit,act,i,t=json.loads(line);counts[u]+=1
   for x,b,n in matches(t,u):hits.append([u,commit,act,i,sha(t),x,b,n,t[x:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));print({u:[(j,x[-1]) for j,x in enumerate(hits) if x[0]==u] for u in counts});json.dump(hits,open('hits.json','w'))
