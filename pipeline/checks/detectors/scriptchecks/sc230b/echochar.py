from fusion import *
more={'uk':'державних нормативно законодавства законодавством визначається здійснюють виконання повноважень підприємств місцевого самоврядування затвердження забезпечення інформації застосування зареєстровано Міністерства постанови України передбачених передбачено встановлених населення території національної комісії управління управлінню затвердити контролю відповідальність центрального затвердженого діяльність організацій','sr':'министарства министарство министар прописује решења обављање поступку поступка прописаних овлашћеног одредбама одредбе обавља закључивања послова јединице локалне самоуправе аутономне покрајине јавних државне службени гласник правилником правилник надлежан министарству организације скупштине скупштина доношења','tr':'belediyesi belediye belediyesinin belediyelerde müdürlüğünün müdürlük başkanlığı müdürünün meclisinin encümeninin yönetmeliğinin uygulama yönetmeliğinde uygulanacak hükümler yürürlüğünden belirtilen hükümlerine kararları kanununun kapsamındaki kapsamına kapsamında hakkında değişiklik yapılmasına yetkilidir yürütülür işlemleri kanununa dayanılarak düzenlenir'}
fold=lambda z:z.translate(str.maketrans('İI','iı')).lower()
lookup={}
for l in lex:
 d={};words=known[l]|set(more[l].lower().split())
 for w in sorted(words):
  if len(w)<6:continue
  for k in range(1,4):
   for j in range(k,len(w)+1):
    z=w[:j]+w[j-k:]
    if z not in words and z not in skip:d[z]=110+k
 lookup[l]=d
# Outside the original national pool only: first-release word joins
joins={}
for l,ws in known.items():
 d={}
 for x in sorted(ws):
  for y in sorted(ws):
   if m:=matches(x+y,l):d[x+y]=m[0][2]
 joins[l]=d
exclude=set("öğrencilerinin yapılmaması belediyeye yapılmamasına законну ilişkinin hallinde uygulamama eğittim законном приправа території yönetmelilik".split())
word=re.compile(r'(?<![\w/@.])[^\W\d_]{7,}(?![\w/@])')
def find(t,l,nat):
 for m in word.finditer(t):
  z=m[0];f=fold(z) if l=='tr' else z.lower();n=lookup[l].get(f) or (not nat and joins[l].get(f))
  if n and f not in exclude and not z.isupper() and (z.islower() or z[1:].islower() or n<=100):yield (*m.span(),n)
if __name__=='__main__':
 hits=[];count=collections.Counter()
 for line in gzip.open('p.gz'):
  part,u,h,a,i,t=json.loads(line);l=lang[u[:2]];count[u[:2],part]+=1
  for x,y,n in find(t,l,part=='national'):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z,part])
 print(count,len(hits),collections.Counter((r[0][:2],r[-1],r[7]) for r in hits));json.dump(sorted(hits),open('more.json','w'))
