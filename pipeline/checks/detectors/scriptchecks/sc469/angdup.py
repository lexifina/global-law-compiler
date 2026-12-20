import re,gzip,hashlib,json,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
fast=re.compile(r'\b(?:thethe|ofof|andand|shallshall|withwith|([a-z]{1,15})[ \u00a0]{2,6}\1|a a|([a-z]{1,12} [A-Za-z]{1,18}(?: [A-Za-z]{1,18}){0,4}) \2)\b')
phr=re.compile(r'(?:of|for|under|in|to|by|on|with|from|at|through|as|into|upon|without) (?:the|a|an|any|this|such|that|each)|(?:shall|will|must|may|would|can|should) (?:be|have|not)|number of|in accordance with|subject to|the required|has made|to comply|for an offence|of the Council')
def matches(t,l):
 if l!='en':return
 for m in fast.finditer(t):
  a,b=m.span();ctx=t[max(0,a-90):b+90]
  if min(a,len(t)-b)<7 or t.count(m[0])!=1:continue
  if not re.search('[a-zA-Z)] $',t[:a]) or not re.match(' [a-zA-Z]',t[b:]):continue
  if re.search(r'[\t|│¦‖#_\f]| {3}|\n | \n',ctx):continue
  if m[1] and m[1] not in 'the and shall of which an or is are be for with any from under this must may in by'.split():continue
  if m[2] and not phr.fullmatch(m[2]):continue
  if m[2] and re.search(r'\b(?:time to|from time|that is|day to|case by|more than|as well|in turn|so far|and on|or on|and so|more or|and over|in and|by and)\b',m[2]):continue
  yield a,b,3 if m[2] else 2 if m[0]=='a a' else 1
if __name__=='__main__':
 hits=[];cnt=collections.Counter();raw=0
 for line in gzip.open('in.gz'):
  part,u,h,act,i,t=json.loads(line);cnt[u]+=1;raw+=len(list(fast.finditer(t)))
  for a,b,n in matches(t,'en'):
   hits.append([part,u,h,act,i,sha(t),a,b,n,t[a:b]])
 hits.sort(key=lambda x:tuple(x));json.dump(hits,open('hits.json','w'));print(cnt,raw,len(hits),collections.Counter(h[-1] for h in hits).most_common(40))
