import gzip,hashlib,json,collections,re
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
pat=re.compile(r'\b(?:a the|the a|the an|an the|a an|an a)\b')
def matches(t,l):
 out=[]
 for m in pat.finditer(t):
  a,b=m.span();left=t[max(0,a-65):a];right=t[b:b+65]
  if l!='en' or not re.search(r'\b[a-z]{2,} $',left) or not re.match(r' [a-z]{3,}\b',right):continue
  if re.search(r'[|\t\r\n=<>#\[\]"]|  ',left[-18:]+m[0]+right[:18]):continue
  if re.match(r' (?:and|or|letter|prefix|sound|word|class|grade|road|plus|minus|symbol|variable|value|means|series|category)\b',right):continue
  if re.search(r'\b(?:letter|symbol|substitute|omit|read|word|insert|replace|variable|class|grade|category) $',left):continue
  out.append((a,b,95))
 return out
if __name__=='__main__':
 hits=[];cnt=collections.Counter()
 for row in gzip.open('input.gz'):
  part,u,h,act,i,t=json.loads(row);cnt[part,u]+=1
  for a,b,n in matches(t,'en'):
   z=t[a:b]
   if t.count(z)==1:hits.append([u,h,act,i,sha(t),a,b,n,z,part])
 print(cnt,len(hits),collections.Counter(h[-2] for h in hits));json.dump(hits,open('hits.json','w'))
