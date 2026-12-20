from rule import *
import collections as C,json,gzip
veto=re.compile('세무|세제|세율|세법|세관|관세|법인세|소득세|부가세|취득세|상속세|증여세|세금|재산세|과세|감세|납세|세액|세입|세출|세원|세수입|면세|稅|税|賦|課徵|課徴|관세청|세정|세외수입|세부담|관세사|賦課')
old=re.compile('改正|従前|経過措置|旧|종전|개정 전|폐지 전|修正前|廢止前|原第|前項|前条|전조|전항|附則|부칙|附則')
def body(c,s):
 if c=='jp':s=re.sub(r'^(?:（[^）]*）\s*)?'+R[c]+r'\s*','',s)
 if c=='kr':s=re.sub('^'+R[c]+r'\s*(?:\([^)]*\))?\s*','',s)
 return re.sub(r'\s+','',s)
modal={'jp':'([^。]{9,})(しなければならない|してはならない)。','tw':'([^。]{3,}?)(應|不得)([^。]{4,})。','kr':r'([^.]{8,})(하여야한다|하여서는아니된다|해서는아니된다)\.'}
defs={'jp':'この(?:法律|政令|省令|規則)において、?「([^」]+)」とは、([^。]+)をいう。','tw':'本(?:法|條例|辦法|規則)所稱「?([^」，：]+)」?，(?:謂|指|係指)([^。]+)。','kr':r'이(?:법|영|규칙)에서["“]([^”"]+)[”"]이?란([^.]+)[을를]말한다\.'}
rep={'jp':r'(?:^|　|\n)([一-龯ァ-ヶーぁ-ん・]{3,65}(?:法|令|規則))(?:（(?:昭和|明治|大正|平成|令和)[^）]{2,45}号）)?は、廃止する。','kr':r'(?:^|[①-⑳)\n])\s*「?([가-힣 ]{3,70}(?:법|령|규정|규칙))」?\s*(?:은|는|을|를)\s*(?:이를\s*)?폐지한다\.','tw':'(?:^|[。\n])「?([一-龯]{2,32}(?:法|條例|規則))」?(?:自本法施行之日起|同時|應予)?廢止。'}
left={'jp':'(?:^|[はにをがでと、。　]|より|又は|及び|基づく)$','kr':'「$','tw':'(?:依|適用|違反|準用|依據|依照)$'}
right={'jp':'(?:第|に|の規定|を)','kr':'(?:제|에따|의규정|을|를)','tw':'(?:第|之規定|規定|所定)'}
def scan(rows):
 cnt=C.Counter();title=C.defaultdict(set);d={};rr=C.defaultdict(list);groups=C.defaultdict(list);found=[]
 ban={(c,a) for c,a,i,t in rows if not i and veto.search(a+t)}
 rows=[x for x in rows if tuple(x[:2]) not in ban and not veto.search(''.join(x[1:]))]
 for c,a,i,t in rows:
  if not i:title[c,re.sub(r'\s','',t)].add(a);continue
  cnt[c,'rows']+=1
  for m in re.finditer(rep[c],t):
   k=re.sub(r'\s','',m[1]);rr[c,k].append((i,m[0].strip()));cnt[c,'repeal']+=1
  if '#art:' not in i:continue
  n=i.split('#art:')[-1]
  if deleted(c,n,t):d[c,a,n]=(i,t);cnt[c,'deleted']+=1
  if old.search(t):continue
  if len(t)>600:continue
  b=body(c,t);m=re.fullmatch(modal[c],b)
  if m:
   k=m[1]+('|' +m[3] if c=='tw' else '');groups[c,a,'opposite',k].append((i,m[2] in ('應','しなければならない','하여야한다')));cnt[c,'modal']+=1
  m=re.fullmatch(defs[c],b)
  if m:groups[c,a,'definition',m[1]].append((i,m[2]));cnt[c,'defined']+=1
 for (c,a,f,k),ls in groups.items():
  for i,v in ls:
   for j,w in ls:
    if i<j and v!=w:found.append((c,f,i,j,k))
 for c,a,i,t in rows:
  if '#art:' not in i or old.search(t):continue
  s=re.sub(r'\s','',t)
  for n,w,b in refs(c,s):
   if not re.match(right[c],s[b+len(w):]):continue
   l=s[max(0,b-100):b];l=l.removesuffix('」') if c=='kr' else l
   if c=='kr' and s[b-1]!='」':continue
   for z in range(max(0,len(l)-92),len(l)-1):
    if not re.search(left[c],l[max(0,z-5):z]):continue
    k=(c,l[z:]);acts=title.get(k,set())
    if not acts and k not in rr:continue
    if a in acts or len(acts)>1:break
    cnt[c,'named']+=1
    if not acts and k in rr:
     j,r=sorted(rr[k])[0];found.append((c,'repealed',i,j,k[1]+w))
    if acts and (c,next(iter(acts)),n) in d:
     j,r=d[c,next(iter(acts)),n];found.append((c,'external',i,j,k[1]+w))
    break
 return sorted(set(found)),sorted(cnt.items())
if __name__=='__main__':
 f,x=scan([json.loads(l) for l in gzip.open('pool.gz')]);print(x,C.Counter(tuple(i[:2]) for i in f));json.dump(f,open('hits.json','w'))
