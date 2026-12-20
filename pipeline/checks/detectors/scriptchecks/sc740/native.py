import re,gzip,hashlib,json,collections,sys
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
letters='a-zçğıöşüâîûа-яіїєґљњјћђџ'
phrase=re.compile(r'(?<![\w\-])(['+letters+r']{3,35}(?: ['+letters+r']{1,35}){1,5})( {1,2})\1(?![\w\-])')
func={'tr':set('ve veya ya ile bir bu her olarak için tarafından göre ilişkin ilgili olan üzere diğer hakkında da kadar ancak aynı herhangi en daha'.split()),'sr':set('у и о с а за на из по да се од са ако до овог овим или који су је као не уколико за које није'.split()),'uk':set('у і й з в а є на по із за до від для та або про що не відповідно цього цих цієї згідно який якщо при щодо також яких'.split())}
base=re.compile(r'(?<!\w)([^\W\d_]{2,35})\s\1(?!\w)',re.I)
def matches(t,l):
 if l not in func or base.search(t):return
 for m in phrase.finditer(t):
  a,b=m.span();w=m[1].split();n=len(w)
  if n!=len(set(w)) or t.count(m[0])!=1 or w[0] in func[l] or len(w[-1])<3:continue
  if min(a,len(t)-b)<6 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];counts=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,act,i,t=json.loads(line);l=dict(tr='tr',rs='sr',ua='uk')[u[:2]];counts[u]+=1
  for a,b,n in matches(t,l):hits.append([u,h,act,i,sha(t),a,b,n,t[a:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));json.dump(hits,open('hits.json','w'))
