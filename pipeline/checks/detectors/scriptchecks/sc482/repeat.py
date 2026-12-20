import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
words={'es':'y o a e u de el en la para por del al con que según se los las un una entre como conforme dentro contra sin será deberá sobre su este esta', 'en':'a the of in to by and or for from under upon that is shall with as any this on provided subject pursuant may at such be an within which all not'}
words={l:sorted(set(w.split())) for l,w in words.items()}
patterns={l:re.compile(r'\b((?:'+'|'.join(w)+r')(?: [^\W\d_]{2,20}){0,3})([ \t\u00a0]{1,4})\1\b') for l,w in words.items()}
def matches(t,l):
 out=[]
 for m in patterns[l].finditer(t):
  a,b=m.span();w=m[1];ph=' ' in w
  if not ph and (len(w)>1 or w in ('u','e')):continue
  if w.startswith(("and ","or ","y ","o ","of fact and","el día","de bienes","del valor","de salud","the members of")) or w=="o":continue
  if w.startswith(('a la vez','de vez','as soon','as far','as well','as much','de tiempo','de acuerdo con lo')):continue
  if not w.islower() or not re.search(r'[^\W\d_]{2,} $',t[:a]) or not re.match(r' [^\W\d_]{3}',t[b:]):continue
  if re.search(r'\b'+w+r'\s+$',t[:a]) or re.match(r'\s+'+w+r'\b',t[b:]):continue
  if not t[b+1].islower() or not t[a-2].islower():continue
  out.append((a,b,110 if ph else 95 if len(w)>1 else 85 if w in ['y','o','a'] else 70))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line);l={'co':'es','ph':'en','pe':'es'}[u[:2]]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(24));json.dump(sorted(hits),open('hits.json','w'))
