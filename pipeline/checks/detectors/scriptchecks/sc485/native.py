import re,gzip,hashlib,json,collections,sys
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
letters='a-zçğıöşüâîûа-яіїєґљњјћђџ'
phrase=re.compile(r'(?<=['+letters+r'] )(['+letters+r']{1,35}(?: ['+letters+r']{1,35}){0,5})( {1,2})\1(?= ['+letters+r'])')
func={'tr':set('ve veya ya ile bir bu her olarak için tarafından göre ilişkin ilgili olan üzere diğer hakkında da kadar ancak aynı herhangi en daha'.split()),'sr':set('у и о с а за на из по да се од са ако до овог овим или који су је као не уколико за које није'.split()),'uk':set('у і й з в а є на по із за до від для та або про що не відповідно цього цих цієї згідно який якщо при щодо також яких'.split())}
base=re.compile(r'(?<!\w)([^\W\d_]{2,35})\s\1(?!\w)',re.I)
def matches(t,l):
 if l not in func or base.search(t):return
 for m in phrase.finditer(t):
  a,b=m.span();w=m[1].split();n=len(w)
  if n!=len(set(w)) or t.count(m[0])!=1 or w[0] not in func[l]:continue
  if min(a,len(t)-b)<6 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  if n==1 and w[0] not in 'у и о с і й з в є та або на за ve veya ile için'.split():continue
  if n==1 and (re.search(r'(?i)\b(?:слов[оа]|тачк[аи]|букв[иа]|літер[аи]|груп[аи]|клас[уа]|ознака|[а-яіїє])\b.{0,20}$',t[max(0,a-32):a]) or re.match(r' [а-яіїє]\b',t[b:])):continue
  if n>1 and w[0] in ("и","или","ve","veya","та","і","або") and (n<3 or not re.match(r" (?:ile|veya|vermişse|или|сада|і)\b",t[b:])):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];counts=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,act,i,t=json.loads(line);l=dict(tr='tr',rs='sr',ua='uk')[u];counts[u]+=1
  for a,b,n in matches(t,l):hits.append([u,h,act,i,sha(t),a,b,n,t[a:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));print(collections.Counter(x[-1] for x in hits).most_common(30));json.dump(hits,open('hits.json','w'))
