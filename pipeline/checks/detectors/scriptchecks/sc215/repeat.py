import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
phrases='a|of the|in the|to the|by the|for the|under the|on the|with the|from the|and the|or the|at the|of a|to a|in a|by a|for a|from a|to be|shall be|may be|shall not|must not|is to|in accordance with|in relation to|in respect of|for the purposes of|subject to|referred to in|of this|in this|under this|other than|as if|is not'.split('|')
patterns={'en':re.compile(r'\b('+'|'.join(phrases)+r')[ \t\u00a0]{1,3}\1\b')}
def matches(t,l):
 out=[]
 for m in patterns[l].finditer(t):
  a,b=m.span();w=m[1]
  if not re.search(r'[a-z]{2,} $',t[:a]) or not re.match(r' [a-z]{3}',t[b:]):continue
  if re.search(r'\b'+w+r'\s+$',t[:a]) or re.match(r'\s+'+w+r'\b',t[b:]):continue
  if w=='a' and re.match(r' (class|grade|level|series|type|part|category)\b',t[b:]):continue
  out.append((a,b,70+10*w.count(' ')+min(len(w),9)))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line)
  for x,y,n in matches(t,'en'):
   z=t[x:y];freq[z]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(8));json.dump(hits,open('hits.json','w'))
