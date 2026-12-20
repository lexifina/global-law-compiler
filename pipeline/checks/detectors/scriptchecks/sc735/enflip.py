import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
lex='''january government universities information expiry future obstruction separately building subject special appearing column committees section regard provisions transit amendment unauthorised contravention establishment secretary thereto department amendments service specified miscellaneous tourism prescribed pleased clause approved agricultural district thirty centre development commercial necessary expression issued commissioner notification required suggestions considered conferred following referred official authorities authority officer director insertion commission regulations regulation committee constitution publication procedure application rules public general notification municipal corporation municipality commencement planning council schedule substituted organisation education institutions administration administrative management association certificate permission business licence registration prescribed register property premises minister november september february hundred thousand'''.split()
fix={}
for w in sorted(set(lex)):
 for i in range(1,len(w)-1):
  a,b=w[i:i+2]
  if a!=b:fix[w[:i]+b+a+w[i+2:]]=w
  if a not in 'aeiou':fix[w[:i]+a+w[i:]]=w
for z in ['casual','causal','entires','tittle','singel','provied','delegatee','decembre','octobre',*lex]:fix.pop(z,None)
pat=re.compile(r'\b[a-zA-Z]{5,35}\b')
def matches(t,l):
 if l!='en':return []
 out=[]
 for m in pat.finditer(t):
  z=m[0].lower()
  if z in fix and not re.search(r'-\s*$',t[:m.start()]):out.append((m.start(),m.end(),100 if len(z)==len(fix[z]) else 80))
 return out
if __name__=='__main__':
 hits=[];c=collections.Counter();cnt=collections.Counter()
 for line in gzip.open('b.gz'):
  p,u,h,a,i,t=json.loads(line);c.update(pat.findall(t.lower()));cnt[p,u[:2]]+=1
  mm=matches(t,'en')
  if len(mm)!=1:continue
  for x,y,n in mm:
   z=t[x:y]
   if t.count(z)==1 and not re.search(r'([a-z])\1\1',t[max(0,x-120):x]+t[y:y+120],re.I):hits.append([p,u,h,a,i,sha(t),x,y,n,z])
 hits=[x for x in hits if c[x[-1].lower()]<=3 and c[fix[x[-1].lower()]]>=100]
 print(cnt,len(hits),collections.Counter(x[-1].lower() for x in hits));json.dump(hits,open('hits.json','w'))
