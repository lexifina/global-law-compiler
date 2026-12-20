import re,sys,gzip,json,hashlib,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
alpha='a-ząćęłńóśźżáčďéěíňřšťúůýžäĺľôŕ'
letters={'pl':'w z i','cs':'v z k s a i','sk':'v z k s a i'}
lead={'pl':'oraz albo lub do pod dla przez przy na od o za ze we po jest są się nie jako że zgodnie według bez przed nad między może w celu których które tego','cs':'nebo na do od při podle se ve pro za ze po je jsou není že bez jako pokud před aby lze musí může','sk':'alebo na do od pri podľa sa vo pre za zo po je sú nie že bez ako ak pred aby musí môže'}
pat=re.compile(r'(?<=['+alpha+r'] )(['+alpha+r']{1,28}(?: ['+alpha+r']{1,28}){0,3}) {1,2}\1(?= ['+alpha+r'])')
triple=re.compile(r'\b['+alpha+r']{2,}([bcdfghjklmnpqrstwxz])\1\1['+alpha+r']{2,}\b')
def matches(t,l):
 for m in pat.finditer(t):
  g=m[1].split();a,b=m.span();n=len(g)
  if g[0] not in (letters[l]+' '+lead[l]).split() or len(set(g))!=n or t.count(m[0])!=1:continue
  if n==1 and (g[0] not in letters[l].split() or re.search(r'(?i)\b(?:[a-z]|litera|lit|písm|punkt|pkt|bod|ust|załącznik)\b.{0,45}$',t[max(0,a-60):a]) or re.match(r' [a-z]\b',t[b:])):continue
  if n>1 and g[0] in ("a","albo","lub","nebo","alebo","i","oraz"):continue
  if n>1 and (len(g[-1])==1 or m[1] in ('od czasu','z dnia','čas od','rok za','krok za')):continue
  if min(a,len(t)-b)<6 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  yield a,b,n
if __name__=='__main__':
 counts=collections.Counter();hits=[];typos=[]
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l='cs' if u=='cz' else u[:2];counts[u]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
  for m in triple.finditer(t):typos.append([u,h,r,i,sha(t),*m.span(),0,m[0]])
 print(counts,collections.Counter((x[0],x[-2]) for x in hits+typos));json.dump(hits,open('hits.json','w'));json.dump(typos,open('triples.json','w'));json.dump(counts,open('counts.json','w'))
