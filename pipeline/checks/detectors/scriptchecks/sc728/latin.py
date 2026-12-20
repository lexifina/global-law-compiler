import re,sys,json,gzip,hashlib,collections
terms={'es':'a al de del el la las los por para que en se con un una y o su sus serán deberá estará podrá como sin sobre conforme según no entre bajo hasta cuando caso mediante esta este estas estos es', 'pt':'a as o os à às ao aos e ou de da do das dos na no nos nas para por que em se com um uma sua seu será deverá poderá como sem sobre conforme não pela pelas pelo pelos desta deste destes destas entre sob até ainda quando caso é termos cujo mediante respetiva respetivo'}
alpha='a-záéíóúüñçãõâêôà'; w=f'[{alpha}]{{1,28}}'
def pattern(words):
 return re.compile(r'(?<=[a-záéíóúüñçãõâêôà] )((?:'+ '|'.join(words.split())+r')(?: '+w+r'){0,4})( {1,2})\1(?= ['+alpha+'])')
patterns={k:pattern(v) for k,v in terms.items()}
base=re.compile(r'(?<!\w)([^\W\d_]{2,35})\s\1(?!\w)',re.I)
def matches(t,l):
 for m in patterns[l].finditer(t):
  group=m[1].split();a,b=m.span();n=len(group)
  if len(set(group))!=n or t.count(m[0])!=1 or base.search(m[0]):continue
  if n==1 and m[1] not in ("e","y"):continue
  if n==1 and (re.search(r"(?i)\b(?:[b-df-np-xz]|al[ií]neas?|letras?|incisos?|apartados?)\b.{0,40}$",t[max(0,a-45):a]) or re.match(r" [a-z]\b",t[b:])):continue
  if n>1 and m[1] in ('caso a','día a','dia a','poco a','pouco a','uno a','um a','frente a','lado a','de vez','de caso','de tempo','de tiempo'):continue
  if n>1 and group[-1] in ("e","y","o","ou"):continue
  if n>2 and group[0] in ("y","e","ou"):continue
  if min(a,len(t)-b)<6 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  yield a,b,n
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
if __name__=='__main__':
 counts=collections.Counter();hits=[]
 for p in sys.argv[1:]:
  for line in gzip.open(p):
   u,commit,act,i,t=json.loads(line);l=u; counts[u]+=1
   for a,b,n in matches(t,l):hits.append([u,commit,act,i,sha(t),a,b,n,t[a:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));print(collections.Counter(x[-1] for x in hits).most_common(20));json.dump(hits,open('hits.json','w'))
