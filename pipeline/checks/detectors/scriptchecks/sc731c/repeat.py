import re,sys,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
words={'pl':'w z do na przez przy dla oraz jest nie lub się został podstawie sprawie zakresie gminy organ ustawy dnia roku określonych należy','cs':'v z k s do na pro při podle nebo jsou se zákona dne obce není tohoto ustanovení musí','sk':'v z k s do na pre pri podľa alebo sú sa zákona dňa obce nie tohto ustanovenia musí'}
words={l:w.split() for l,w in words.items()}
patterns={l:re.compile(r'\b('+'|'.join(w)+r')([ \t\u00a0]{1,4})\1\b') for l,w in words.items()}
def matches(t,l):
 out=[]
 for m in patterns[l].finditer(t):
  a,b=m.span();w=m[1]
  if len(w)>1 and len(m[2])==1:continue
  if not re.search(r'[a-ząćęłńóśźżáčďéěíľňřšťúůýž]{2,} $',t[:a]) or not re.match(r' [a-ząćęłńóśźżáčďéěíľňřšťúůýž]{3}',t[b:]):continue
  if re.search(r'\b'+w+r'\s+$',t[:a]) or re.match(r'\s+'+w+r'\b',t[b:]):continue
  out.append((a,b,100 if len(w)>2 else 85 if len(w)==2 else 70))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line); l='cs' if u.startswith('cz') else u[:2]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(24));json.dump(hits,open('hits.json','w'))
