import re,hashlib,json,gzip,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
lexicon={'sl':'''besedila besedilo besedilu cestah cestnega cestnem delavca delavcev delavec delovanja delovanje delovna delovnega delovnih delovno direktor direktorja direktorju dodajo dodata dokazil dokazila dokazilo določa določajo določbi določbo določen določena določenem določeni določenim določenimi določi določijo določil določila določitev določiti dolžan dolžina dolžine dolžna dolžni dopolnitev dopolnitvah dopolnitvami dopolnitve dovoljenj dovoljenja dovoljenje evidenc evidence evidenci evidenco fizična fizične fizičnih glasila glasilu gospodarska gospodarske gospodarskega gospodarskih gospodarsko gradbena gradbenega gradbenih gradbeno gradnja gradnje gradnji gradnjo infrastrukture infrastrukturo inšpektor izobraževanja izobraževanje izvaja izvajajo izvajalca izvajalcev izvajalci izvajalcu izvajanjem izvajanju izvajati javnega javnem javnih javnim javnimi javnost javnosti katastrske katastrski komisij komisija komisije komisiji komisijo komunalna komunalne komunalnega komunalnih komunalno kulturne kulturnega kulturnih meseca mesecev mesecih nadomesti nadomestijo nadzor nadzora nadzoru največ največja največje naslednja naslednje naslednjega naslednjem naslednji naslednjih načrta načrtom načrtov načrtovanega načrtovani načrtovanih načrtovanja načrtovanje načrtovanju načrtu obdobja obdobje obdobju objave objavljen objavljena objavljeni objavljeno objavo objekt objekta objektih objektom objektov objektu območij območjem območjih obvezne obvezno obveznost občinah občinam občinami občino občinske občinskih občinskimi občinsko odbora odboru odgovoren odgovorna odločanja odločbi odločitev odločitve odpadki odpadkov odpadne odpadnih odvajanja odvajanje okolja okolje okoljem okolju opravlja opravljajo opravljati opreme opremljanja organa organi organizacij organizacija organizacije organizacijo organov organu osebah osebami oskrbe oskrbo parcel parcelah parcele podatka podatkih podatkovne podlaga podlage podlagi področja področje področjih področju pogodb pogodba pogodbe pogodbenih pogodbeno pogodbi pogodbo pogoja pogojih posebna posebne posebnega posebni posebnih posebno poslovanje postopki postopkih postopkom postopkov poteka površin površina površinah površine površini površinskega pravico pravila pravilih pravna pravne pravnih pravnim pravnimi predlog predloga predlogom predlogu predloži predložiti predpisa predpisane predpisanih predpisanimi predpisih predpisom preneha prenehajo prenehanja prenehanje prenehanju preteku prijava prijave prijavi prijavo pristojen pristojna pristojnem pristojnih pritožba pritožbe pritožbo program programa programi programov programu prometa prometne prometnega prometnih prometno prometu prostorska prostorske prostorskega prostorskem prostorski prostorskih prostorskim prostorskimi prostorsko ravnanja ravnanje razpis razpisa razpisne razpisom razpisu seznam seznama sklepa sklepom sklepu služba službami službe službi službo socialne socialnega socialnih soglasja soglasje soglasjem splošne splošnega splošni splošnih splošno sprejema sprejet sprejetja sprejme sprememb sprememba spremembah spremembe spremembi stavbah stavbami stavbe stavbna stavbnega stavbnih svetom trajanja trajanje uporaba uporabe uporabi uporabnik uporabnika uporabniki uporabnikov uporabniku uporabo uprava upravi upravičen upravičenca upravičencev upravičenci upravnega upravnem upravni upravnih uradnega uradni uradnih uradno ureditev ureditve ureditvi ustanovitelj ustanovitelja velikost vestniku višina višine vložiti vložitve vročitve vročitvi vsebina vsebine vsebino vsebuje vsebujejo vzdrževanja vzdrževanje vzdrževanju zagotavlja zagotavljajo zagotavljanja zagotoviti zahtev zahteva zahtevajo zahtevanih zahtevek zavoda zavodom zavodu začnejo zbiranja zbiranje zdravja zemljiščem zemljiščih zemljišču čiščenja čiščenje članice članom članov članstvo črtajo številka številke številki številko župana'''}
bad={};patterns={};words={};exclude=set("programma programmi parcelle parceel".split())
for l,line in lexicon.items():
 good=set(line.lower().split());d={};amb=set()
 for w in sorted(good):
  if len(w)<6:continue
  for j in range(1,len(w)-1):
   for z,n in [(w[:j]+w[j]+w[j:],100)]:
    if z in good or z in exclude or len(z)<6:continue
    if z in d and d[z][0]!=w:amb.add(z)
    d[z]=(w,n)
 bad[l]={k:v for k,v in d.items() if k not in amb}
 patterns[l]=re.compile(r"\b\w{6,}\b")
 words[l]=sorted({k[:3] for k in bad[l]})
def matches(t,l):
 return [(*m.span(),bad[l][m[0].lower()][1]) for m in patterns[l].finditer(t) if m[0][1:].islower() and m[0].lower() in bad[l]]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line);l={'gr':'el','si':'sl','hr':'hr'}[u[:2]]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),len(freq),freq.most_common(10));json.dump(hits,open('hits.json','w'))
