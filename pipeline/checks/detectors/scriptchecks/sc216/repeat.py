import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-zÄÖÜäöüß]{6,60}\b');words={}
dup=re.compile(r'([a-zäöüß]{2,16})\1')
def candidates(t):
 for m in pat.finditer(t):
  w=m[0].lower()
  for d in dup.finditer(w):
   yield m,w,w[:d.start()]+w[d.start()+len(d[1]):]
repairs=dict(zip('enteignungsgesesetz gegegeben fachkommissionenen lösungenen schlichtungsververfahrens tonaufaufzeichnungen ververwendungs vorsitzendende zuzurückzustellen'.split(),'enteignungsgesetz gegeben fachkommissionen lösungen schlichtungsverfahrens tonaufzeichnungen verwendungs vorsitzende zurückzustellen'.split(),strict=True))
def matches(t,u):
 return [(m.start(),m.end(),100 if len(w)-len(s)>=3 else 90) for m,w,s in candidates(t) if repairs.get(w)==s and not re.search(r"-\s+$",t[:m.start()])]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line);freq.update(w.lower() for w in pat.findall(t))
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[r[-1].lower()]<=2 and freq[repairs[r[-1].lower()]]>=5]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
