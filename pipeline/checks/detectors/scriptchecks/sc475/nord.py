import re,json,hashlib,sys,gzip,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
word='[a-zäöåæøõšž]{1,38}'
pat=re.compile(r'(?<=[a-zäöåæøõšž] )('+word+'(?: '+word+r'){0,4}) {1,2}\1(?= [a-zäöåæøõšž])')
triple=re.compile(r'\b[a-zäöåæøõšž]{2,}([bcdfghjklmnprstvw])\1\1[a-zäöåæøõšž]{2,}\b')
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();w=m[1].split();n=len(w)
  if n==1 and not (l=='nb' and w[0] in ('i','å') or len(w[0])>=2 and '  ' in m[0]):continue
  if len(set(w))!=n or min(a,len(t)-b)<7 or t.count(m[0])!=1:continue
  if re.search(r'[|\t#¦]| {3}|\b(?:bokstav|punkt|klasse|vedlegg|del|gruppe|ledd)\b',t[max(0,a-42):b+28],re.I):continue
  if n==1 and (re.search(r'\b[a-z]\b.{0,24}$',t[:a]) or re.match(r' [a-z]\b',t[b:])):continue
  if n==1 and l!='nb':continue
  if n>1:
   if l=='nb' and (w[0] not in 'det kan skal ikke til ved andre medhold er som må'.split() or set(w)&{'og','eller','som'}):continue
   if l=='et' and (set(w)&{'ja','või','ehk'} or not set(w)&{'ei','ole','antud','toimub','jõustub','esitatakse','peab','on'}):continue
   if l=='fi' and (set(w)&{'ja','tai','sekä','taikka'} or not set(w)&{'on','ei','saa','tulee','voidaan','pitää'}):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];run=[]
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l={'fi':'fi','no':'nb','ee':'et'}[u[:2]]
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
  for m in triple.finditer(t):run.append([u,h,r,i,sha(t),*m.span(),0,m[0]])
 print(collections.Counter((x[0],x[-2]) for x in hits+run));json.dump(hits,open('hits.json','w'));json.dump(run,open('runs.json','w'))
