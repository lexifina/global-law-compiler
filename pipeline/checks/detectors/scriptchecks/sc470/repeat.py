import gzip,hashlib,json,collections,re
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
fast=re.compile(r'\b(?:thethe|ofof|andand|shallshall|withwith|([a-z]{1,15})[ \u00a0]{2,6}\1|a a|([a-z]{1,12} [A-Za-z]{1,18}(?: [A-Za-z]{1,18}){0,2}) \2|((?:the|to|of|shall|must|and|for|in|or|by|any|with|under|from)), \3)\b')
phr=re.compile(r'(?:of|on|to|in|with|from|for|by|under|at|as|into|before|after|within|that|and|or) (?:a|an|the|any|this|such|each|that|every)|(?:may|shall|must|will|would|should) (?:not|have|be)|in accordance with|subject to|in respect of|the provisions of|of this (?:Act|section)|for the purposes of')
def matches(t,l):
 out=[]
 for m in fast.finditer(t):
  a,b=m.span()
  if not re.search(r'[a-z]{2,} $',t[:a]) or not re.match(r' [a-zA-Z]{3}',t[b:]):continue
  if re.search(r'[\t|#_]| {3}|\n | \n',t[max(a-80,0):b+80]):continue
  if m[1] and m[1] not in 'the of shall and in any or by an with from must for under'.split():continue
  if m[2] and not phr.fullmatch(m[2]):continue
  if m[3]:continue
  if m[2] in ("or any","and any","may be") or m[0]=="a a" and t[b:].startswith(" road"):continue
  if m[0]=='a a' and re.match(' (?:and|or|letter|plus|minus|class|grade)\\b',t[b:]):continue
  out.append((a,b,95 if m[2] else 85 if m[1] else 75))
 return out
if __name__=='__main__':
 hits=[];cnt=collections.Counter()
 for row in gzip.open('input.gz'):
  part,u,h,act,i,t=json.loads(row);cnt[part,u[:2]]+=1
  for a,b,n in matches(t,'en'):
   z=t[a:b]
   if t.count(z)==1:hits.append([u,h,act,i,sha(t),a,b,n,z,part])
 print(cnt,len(hits),collections.Counter(h[-2] for h in hits));json.dump(hits,open('hits.json','w'))
