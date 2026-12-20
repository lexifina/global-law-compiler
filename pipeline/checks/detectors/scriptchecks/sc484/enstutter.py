import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
fix=dict(zip('instititute programmmes gazettte appplication assesssment autthority summarry'.split(),'institute programmes gazette application assessment authority summary'.split(),strict=True))
pat=re.compile(r'\b[a-zA-Z]{7,35}\b')
def matches(t,l):
 if l!='en':return []
 return [(m.start(),m.end(),100 if re.search(r'(.)\1\1|(..)\2',m[0].lower()) else 90) for m in pat.finditer(t) if m[0].lower() in fix and not re.search(r'-\s*$',t[:m.start()])]
if __name__=='__main__':
 hits=[];c=collections.Counter()
 for line in gzip.open('b.gz'):
  p,u,h,a,i,t=json.loads(line);c.update(pat.findall(t.lower()))
  for x,y,n in matches(t,'en'):
   z=t[x:y]
   if t.count(z)==1:hits.append([p,u,h,a,i,sha(t),x,y,n,z])
 hits=[x for x in hits if c[x[-1].lower()]==1 and c[fix[x[-1].lower()]]>=100]
 print([(x[1],x[-1]) for x in hits]);json.dump(hits,open('hits.json','w'))
