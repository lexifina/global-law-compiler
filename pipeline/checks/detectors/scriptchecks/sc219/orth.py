import hashlib,json,gzip,collections,re,sys
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
lang=dict(nl='nl',dk='da',se='sv')
groups={
'nl': [('van met voor door op in bij naar aan binnen volgens krachtens omtrent tussen betreffende ingevolge overeenkomstig vanuit zonder onder gedurende tegen uit indien wanneer stelt wordt worden omvat geldt kan dient is heeft dat als en of tot','de het een'),('de het dit deze die','gemeente aanvraag vergunning verordening regeling aanvrager vergunninghouder burgemeester bevoegdheid voorwaarden artikel besluit toepassing betrokken betrokkenen college openbare uitvoering beschikking bepaling'),('als zoals','bedoeld bepaald omschreven'),('bedoeld bepaald omschreven opgenomen vermeld vastgesteld','in bij onder'),('in','aanmerking werking verband strijd afwijking artikel'),('op','grond verzoek basis'),('ten','behoeve aanzien opzichte laste'),('van','toepassing belang kracht'),('met','betrekking ingang inachtneming')],
'da':[('af fra i til på med uden efter for over under ved om mellem når inden hvis at og eller skal er kan som har gælder fastsætter træder','den det de en et denne dette disse'),('i','henhold medfør forbindelse overensstemmelse kraft stedet'),('til','brug kommunalbestyrelsen'),('med','henblik virkning'),('af efter','loven bekendtgørelsen ministeren'),('omfattet','af'),('henhold','til'),('den det denne dette','enkelte bekendtgørelse følgende pågældende')],
'sv':[('på av med till från enligt gäller är inom för vid mellan och eller om','den det de en ett denna detta följande'),('på','sträckan vägen båda norra södra östra västra'),('får','inte endast fordon'),('i','riktning korsningen kraft'),('meter','norr söder öster väster före efter från'),('norr söder öster väster','om'),('färdas','med'),('träder','i'),('är','förbjudet'),('följande','lokala trafikföreskrifter'),('denna','föreskrift'),('dessa','föreskrifter'),('högre','hastighet'),('gäller','inte')]
}
bad={}
for l,rows in groups.items():
 for left,right in rows:
  for x in left.split():
   for y in right.split():
    if len(x+y)>=5 and not re.search(r'(.)\1\1',x+y):bad[x+y]=(l,x+' '+y,100 if len(x+y)>=9 else 90)
pat=re.compile(r'\b(?:'+'|'.join(sorted(bad))+r')\b')
allow=set("""vande voorde vanhet opgenomenin denfølgende afdet tildenne afden opbasis opgrond hetcollege metde detoepassing opverzoek zoalsbedoeld uitde bedoeldin aanhet toteen doorde deburgemeester inhet enligtdet dessaföreskrifter påsträckan högrehastighet dennaföreskrift träderi fårinte färdasmed meterfrån gällerinte ärförbjudet följandetrafikföreskrifter norrom söderom västerom österom""".split())
assert allow<=bad.keys(),allow-bad.keys()
pat=re.compile(r'\b(?:'+'|'.join(sorted(allow))+r')\b')
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();z=m[0];k,w,n=bad[z]
  if k!=l or z not in allow or t.count(z)!=1:continue
  if l=="sv" and (z in {"söderom","österom","västerom","norrom"} or t[b:].startswith((" det "," förasmed "))):continue
  if re.search(r'[|\t#¦<>«»“”"\[\]]| {3}|\b(?:lees|vervangen|rettelse|ændres|udgår|ersätts|rättelse|läs|sic)\b',t[max(0,a-100):b+100],re.I):continue
  if not re.search(r'[a-zåäöøæé]{2,} $',t[:a]) or not re.match(r'(?: [a-zåäöøæé]{2}|[.,;](?: |$))',t[b:]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];tot=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l=lang[u[:2]];tot[l]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
 print(tot,collections.Counter(x[0][:2] for x in hits));json.dump(hits,open('hits.json','w'))
