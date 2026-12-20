import json,gzip,re,sys,hashlib
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
rule=re.compile(r'\b(?:Nothing in|Subject to|under) ((?:this|the) (?:Law|Act|Order)) \1(?= shall (?:affect|apply|prevent)\b)|\b(?:this Law|the Act|the Order) ((?:shall|must) be the) \2(?= (?:High Court|Minister|Governor)\b)')
def matches(t,l):
 if l!='en':return
 for m in rule.finditer(t):yield m.start(m.lastindex),m.end(),3
if __name__=='__main__':
 hits=[];cnt=0
 for row in gzip.GzipFile(fileobj=sys.stdin.buffer,mode='rb'):
  p,u,h,a,i,t=json.loads(row)
  if u!='ng-kaduna-kdsg-library':continue
  cnt+=1
  for x,y,n in matches(t,'en'):hits.append([p,u,h,a,i,sha(t),x,y,n,t[x:y]])
 print(cnt,len(hits),file=sys.stderr);print(json.dumps(hits))
