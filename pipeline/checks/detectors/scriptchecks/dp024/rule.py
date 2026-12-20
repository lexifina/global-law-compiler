import re,datetime
months='ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie'.split()
cite=re.compile(r'\b(Leg(?:ea|ii)|Hotărâr(?:ea|ii) Guvernului|Ordonan[țţ](?:a|ei) (?:de urgen[țţ]ă a )?Guvernului) nr\. *(\d{1,4})/(19\d\d|20\d\d)\b([^;\n]{0,300}?), publicat[ăe] în Monitorul Oficial al României, Partea I, nr\. *([\d.]+) din (\d\d?) ([a-z]+) (\d{4})\b',re.I)
origin=re.compile(r'first version is the (?:law|government decision|emergency ordinance|ordinance) as published in Monitorul Oficial nr\. ([\d.]+) of (\d+ [A-Z][a-z]+ \d{4}) \((?:document |DetaliiDocument(?:Afis)?\/)(\d+)[ )]')
def mentions(t):
 for m in cite.finditer(t):
  kind,n,y,body,k,d,b,z=m.groups()
  if y!=z or re.search(r'nr\.|republic|publicat|art\.',body,re.I):continue
  try:day=datetime.date(int(z),months.index(b.lower())+1,int(d)).isoformat();num=int(k.replace('.',''))
  except ValueError:continue
  knd='lege' if kind.lower().startswith('leg') else 'hg' if kind.lower().startswith('hot') else 'oug' if 'urgen' in kind.lower() else 'og'
  yield f'{knd}/{y}/{n}',[num,day],m[0]
def meta(t,url):
 ms=origin.findall(t)
 if len(ms)!=1:return
 k,d,u=ms[0]
 if url.endswith('/'+u):return [int(k.replace('.','')),datetime.datetime.strptime(d,'%d %B %Y').date().isoformat()]
def mismatch(a,b):return sum(i!=j for i,j in zip(a,b))==1 and a[1][:4]==b[1][:4]
