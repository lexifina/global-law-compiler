import re,json,hashlib,gzip,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
lang={'ua':'uk','tr':'tr','rs':'sr'}
lex={
'uk':'''цього цим цьому цієї цією цих ці порядок умови відповідно згідно на до та або і за не з у в від про при для щодо якщо під час України закону законом закон статті статтею частини пункту положення положенням органів органи державної державного органу виконавчої влади діяльності здійснення визначених визначеному встановленому порядку права обов'язки особи осіб особа може має здійснюється набирає чинності Кабінету Міністрів рішення рішенням ради разі строк протягом днів дня його їх що є які як а також інші інших''',
'sr':'''овог овим овога овом ове ову овој ових овај за од до на у по се и или из са је не ако као за који која које издаје врши члана члану чланом закона законом закон одлуке одлуком правилника правилником става ставу тачке тачки складу начин поступак дана рок року органа орган под условима надлежног може дужан дужна лица лице прописима прописане Републике Србије управе послове ради када односно да су број став право обавезе рад рада другим других као што''',
'tr':'''bu bir ve veya ile için olarak göre kadar tarafından halinde olan olmak üzere gereğince sayılı tarihli kanun kanunun kanuna madde maddesi maddesine maddesinin maddesinde yönetmelik yönetmeliğin yönetmelikte yönetmeliği yönetmelikle hükümleri uygulanır yürürlüğe girer yürütür edilir edilirken edilir edilirken yapılır yapılması yapılacak yapılacak olan edilir ilgili diğer her türlü iş işlemler usul esaslar esasları eğitim öğretim araştırma üniversitesi genel müdürlüğü bakanlığı kurulu yönetim kurulunun karar görev yetki sorumlulukları en az fazla yıl gün içinde denetim yüksek lisans öğrenci öğrencilerin ilişkin dair uygun usulüne göre aynı birinci ikinci üçüncü fıkrası fıkrasında fıkrasına aşağıdaki şekilde yer alan idari mali ihtiyaç duyulan'''}
# special targeted forms; exclude plausible compounds or suffixes
skip=set('подтачке подтачки радилице kararıle yükseköğretim підпункту нездійснення невизначеному недержавного недержавної yada veya ileve içinve вразі щодо підчас тому може ако као како става или која даје иако односно када после заса ове овај издаје нена дада суза закон закону року наша'.split())
patterns={}; gates={};known={}
for l,s in lex.items():
 words=set(s.lower().split()); w='|'.join(sorted(words,key=lambda x:(-len(x),x)));known[l]=words
 # exact token, avoid URL and codes
 patterns[l]=re.compile(r'(?<![\w/@.])('+w+')('+w+r')(?![\w/@])',re.I)
 gates[l]=r"(?i)(^|[^\p{L}])("+w+")("+w+r")([^\p{L}]|$)"
def matches(t,l):
 out=[]
 for m in patterns[l].finditer(t):
  x,y=m.groups();z=m[0].lower()
  if l in {"uk","sr"} and x.lower() in {"не","під"}:continue
  if len(z)<8 or z in skip|known[l] or m[0].isupper():continue
  if l=='tr' and (y.lower() in {'ile','bir','gün','yıl','dair'} or x.lower() in {'bir','her','en','aynı','bu'} and y.lower() in {'gün','yıl','bir'}):continue
  if l=='uk' and y.lower() in {'є','і','а','з','у','в'}:continue
  if l=='sr' and y.lower() in {'у','и','је','су'}:continue
  out.append((*m.span(),100 if min(len(x),len(y))>=3 else 80))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line);l=lang[u]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(30));json.dump(hits,open('hits.json','w'))
