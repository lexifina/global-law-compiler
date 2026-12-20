import re,gzip,hashlib,json,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
func='the|of|or|an|and|to|by|on|for|is|be|shall|may|any|with|from|such|under|where|that|this|which|not|in'
pat=re.compile(r'(?<=[a-z] )(?:(?P<f>'+func+r')(?P=f)|(?P<s>'+func+r') {2,8}(?P=s)|(?P<p>[a-zA-Z]{1,18}(?: [a-zA-Z]{1,18}){1,5}) (?P=p)|a a)(?= [a-zA-Z])')
def matches(t,l):
 if l!='en':return
 for m in pat.finditer(t):
  a,b=m.span();n=3 if m['p'] else 2 if m['f'] else 1
  if min(a,len(t)-b)<6 or t.count(m[0])!=1 or re.search(r'[|\t\f│¦‖#]',t[max(0,a-70):b+70]):continue
  if m["p"] and not re.fullmatch(r"(?:of|for|as|in|on|by|to|from|under|with) (?:the|an|a)|(?:shall|may) be(?: the)?|the provisions of|days from the|number of|issuance of|of or incidental|be cited as|a joint|of an animal|or diplomas to candidates|required for mandatory notification as|distribution of health facilities|any document|a list",m["p"]):continue
  if m["f"] in ("to","an","by","or","in","on","is","be","that") or m["s"] in ("that","to"):continue
  if re.search(r" {3,}|\n +| +\n",t[max(0,a-85):b+85]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[]
 for line in gzip.open('in.gz'):
  part,u,h,act,i,t=json.loads(line)
  for a,b,n in matches(t,'en'):
   print(u[:2],t[a-25:b+26].replace('\n',' '));hits.append([part,u,h,act,i,sha(t),a,b,n,t[a:b]])
 json.dump(hits,open('hits.json','w'));print(len(hits))
