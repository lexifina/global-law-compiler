import re,sys,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
# Paradigm rows: ordinary forms in corresponding slots, not a productive grammar
rows={
'pl':[
('niniejsza niniejszej niniejszą','ustawa ustawy ustawą;umowa umowy umową;uchwała uchwały uchwałą;decyzja decyzji decyzją;konwencja konwencji konwencją'),
('niniejsze niniejszego niniejszym','rozporządzenie rozporządzenia rozporządzeniu;zarządzenie zarządzenia zarządzeniu;porozumienie porozumienia porozumieniu;obwieszczenie obwieszczenia obwieszczeniu'),
('niniejszy niniejszego niniejszym','artykuł artykułu artykule;rozdział rozdziału rozdziale;regulamin regulaminu regulaminie;załącznik załącznika załączniku'),
('tej','ustawy;umowy;uchwały;decyzji'),
],
'cs':[
('tento tohoto tomuto tomto tímto','zákon zákona zákonu zákoně zákonem;předpis předpisu předpisu předpisu předpisem;článek článku článku článku článkem;zákoník zákoníku zákoníku zákoníku zákoníkem'),
('tato této tuto touto','vyhláška vyhlášky vyhlášku vyhláškou;smlouva smlouvy smlouvu smlouvou;dohoda dohody dohodu dohodou;úmluva úmluvy úmluvu úmluvou'),
('toto tohoto tomuto tomto tímto','nařízení nařízení nařízení nařízení nařízením;ustanovení ustanovení ustanovení ustanovení ustanovením')],
'sk':[
('tento tohto tomuto tomto týmto','zákon zákona zákonu zákone zákonom;predpis predpisu predpisu predpise predpisom;článok článku článku článku článkom'),
('táto tejto túto touto','vyhláška vyhlášky vyhlášku vyhláškou;zmluva zmluvy zmluvu zmluvou;dohoda dohody dohodu dohodou;smernica smernice smernicu smernicou'),
('toto tohto tomuto tomto týmto','nariadenie nariadenia nariadeniu nariadení nariadením;ustanovenie ustanovenia ustanoveniu ustanovení ustanovením')]}
valid=collections.defaultdict(set); patterns={}
for l,groups in rows.items():
 left=set();right=set()
 for prefix,nouns in groups:
  for noun in nouns.split(';'):
   left.update(prefix.split());right.update(noun.split());valid[l].update(zip(prefix.split(),noun.split(),strict=True))
 if l=='pl':
  for n in 'ustawę umowę uchwałę decyzję konwencję'.split():right.add(n);valid[l].add(('niniejszą',n))
  # instrumental, dative
  for n in 'rozporządzeniem zarządzeniem porozumieniem obwieszczeniem artykułem rozdziałem regulaminem załącznikiem'.split():right.add(n);valid[l].add(('niniejszym',n))
  valid[l].add(('tej','konwencji'))
 if l in ('cs','sk'):
  for n in ('vyhlášce smlouvě dohodě úmluvě' if l=='cs' else 'vyhláške zmluve dohode smernici').split():right.add(n);valid[l].add(('této' if l=='cs' else 'tejto',n))
 patterns[l]=re.compile(r'\b('+'|'.join(sorted(left))+r') (?:'+'|'.join(sorted(right))+r')\b',re.I)
def matches(t,l):
 if l not in patterns:return []
 out=[]
 for m in patterns[l].finditer(t):
  x,y=m[0].lower().split()
  if (x,y) in valid[l] or not m[0].split()[1].islower():continue
  if x in ('toto','tento','tato','táto','niniejsze','niniejsza','niniejszy','tímto','týmto'):continue
  if l=='pl' and re.search(r'(?i)\b(?:ustawy|tytule|ustawie|rozporządzeniu|artykułu|umowy|ustawą|rozporządzenia|umowie|uchwały) $',t[:m.start()]):continue
  if l in ('cs','sk') and (x,y)==('tomto','zákonu'):continue
  out.append((*m.span(),100 if x.startswith('niniej') or x in ('tohto','tohoto','tejto','této') else 80))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line); l='cs' if u.startswith('cz') else u[:2]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(24));json.dump(hits,open('hits.json','w'))
