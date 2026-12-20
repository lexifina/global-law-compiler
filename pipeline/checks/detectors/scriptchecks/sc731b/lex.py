import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
words=set('''slovenskej slovenská republiky národnej parlamentu európskej európskeho európskych spoločenstva
ministerstvo ministerstva ministerstvom ministerstvu generálne riaditeľstvo predseda predsedu prezidenta ústredného
nariadenie nariadenia nariadením vyhláška vyhlášky vyhláškou zákonov zákonom zákonníka zákonník ustanovenia ustanovenie ustanovení ustanovuje ustanoví ustanovením ustanoveniach
odseku odsekoch odsekov odsekmi písmena písmenom dopĺňa nahrádza nahrádzajú doterajší doterajšie vypúšťa vypúšťajú poznámka poznámky odkazom prílohy prílohe príloha prílohu prílohou
osobitného osobitným osobitných osobitnými predpisu predpisom predpisov predpisoch predpisy predpismi právnych právneho právnická právnickej právnických fyzickej fyzická fyzických
neskorších predchádzajúceho príslušný príslušného príslušnej príslušným príslušná príslušných rozhodnutie rozhodnutia rozhodnutím rozhodnutiu rozhodnutí právoplatnosti právoplatné rozhoduje
účinnosť účinnosti nadobúda nadobudnutia nadobudnutím vyhlásenia vyhlásenie účinného účinným účinných prechodné
povinnosť povinnosti povinností povinný povinná povinné oprávnený oprávnená oprávnenie oprávnenia oprávnených oprávneného vykonáva vykonávajú vykonávania vykonávanie vykonanie vykonania výkonom výkonu činnosti činnosť činností činnosťou
ustanovených podmienok podmienky podmienkach rozsahu spôsobom spôsobu vzťahuje vzťahujú nevzťahuje nevzťahujú súvislosti súčasťou najneskôr najviac najmenej najmä vrátane prípade prípadoch potrebné potrebných skutočnosti skutočností
poskytovanie poskytovania poskytovateľ poskytovateľa poskytuje poskytnutie poskytnutia zdravotnej zdravotníctva zdravotného starostlivosti sociálneho sociálnych poistenia poisťovne poisťovňa zabezpečenie zabezpečenia bezpečnosti ochrany životného prostredia
zamestnanec zamestnanca zamestnávateľ zamestnávateľa zamestnancov pracovného pracovných pracovnej pracovnom pracoviska služobného služobný služobných príslušník policajného policajný
orgánom orgánov štátnej štátneho verejnej verejného verejných samosprávy samosprávneho správneho konania konanie konaní účastník účastníka účastníkov odvolanie odvolania žiadosti žiadosť žiadateľ žiadateľa podania podanie vydanie vydania vydané vydáva povolenie povolenia oznámenie oznámenia písomne písomné písomnej
spoločnosti spoločnosť spoločností spoločnosťou organizácie organizácia organizácií podnikateľ podnikateľa inštitúcie školstva vzdelávania vzdelávanie výskumu hospodárstva spravodlivosti dopravy vnútra okresného okresný území územia územného
zmluvných zmluvnej zmluvné zmluvou dohody dohoda dohovoru dohovor zmluvná zmluvnými medzinárodnej medzinárodných členského členských členskom zahraničných zahraničnej
informácie informácií údajov registra evidencie evidenciu registrácie dokumentácie dokumentov obsahuje obsahovať náležitosti osvedčenie osvedčenia potvrdenie potvrdenia preukazu preukázať vlastníctva vlastníka nehnuteľnosti nehnuteľností pozemkov zodpovednosti zodpovedá porušenie porušenia priestupku povinnosťou zabezpečuje zabezpečiť dodržiavanie uplatňuje ustanovujú'''.split())
bad={};amb=set()
for w in sorted(words):
 for j in range(1,len(w)-2):
  for y,n in [(w[:j]+w[j+1]+w[j]+w[j+2:],100),(w[:j]+w[j+1:],85)]:
   if y in words or len(y)<7 or re.search(r'(.)\1\1',y):continue
   if y in bad and bad[y][0]!=w:amb.add(y)
   bad[y]=(w,n)
for y in amb:bad.pop(y)
exclude=set("zákoník zákoníka prepisu prepisy prepisov prepisom prepismi prechádzajúceho osobitého osobitým odolanie naradenia vťahuje nevťahujú preseda starostivosti".split())
for y in exclude:bad.pop(y,None)
patterns={'sk':re.compile(r'\b(?:'+'|'.join(sorted(bad))+r')\b',re.I)}
def matches(t,l):
 if l!='sk':return []
 return [(*m.span(),bad[m[0].lower()][1]) for m in patterns[l].finditer(t) if m[0][1:].islower()]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line); l='cs' if u.startswith('cz') else u[:2]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(24));json.dump(hits,open('hits.json','w'))
