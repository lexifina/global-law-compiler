import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
words={'el':'ή ο η οι τα το για και από του την με των της να σε στο κατά που στον είναι σύμφωνα ότι στις στις', 'hr':'u s i o a za na od koji je se te ili iz kao da prema stavka članka ovog zakona', 'sl':'v z s k h in za na od ki je se ali iz kot da po tega člena zakona'}
words={l:sorted(set(w.split())) for l,w in words.items()}
patterns={l:re.compile(r'\b((?:'+'|'.join(w)+r')(?: [^\W\d_]{2,20}){0,3})([ \t\u00a0]{1,4})\1\b') for l,w in words.items()}
def matches(t,l):
 out=[]
 for m in patterns[l].finditer(t):
  a,b=m.span();w=m[1];ph=' ' in w
  if not ph and len(w)>1 and len(m[2])==1:continue
  if w in ("η","ή","ο","a") or w.startswith(("ali samostoj","ή ","i obrazovanje","za ugljični","od izmjerene")):continue
  if not w.islower() or not re.search(r'[^\W\d_]{2,} $',t[:a]) or not re.match(r' [^\W\d_]{3}',t[b:]):continue
  if re.search(r'\b'+w+r'\s+$',t[:a]) or re.match(r'\s+'+w+r'\b',t[b:]):continue
  if not t[b+1].islower() or not t[a-2].islower():continue
  out.append((a,b,110 if ph else 95 if len(w)>1 else 85 if w in ['u','v','i','ή'] else 70))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line);l={'gr':'el','si':'sl','hr':'hr'}[u[:2]]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(24));json.dump(sorted(hits),open('hits.json','w'))
