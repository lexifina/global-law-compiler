import hashlib,json,gzip,collections,re,sys
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
lang=dict(nl='nl',dk='da',se='sv')
lex={
'da':'''bekendtgørelse bekendtgørelsen bestemmelser bestemmelserne bestemmelse ansøgning ansøgningen ansøgeren tilladelse tilladelsen myndigheder myndighederne myndighed kommunalbestyrelsen ministeren nærmere betingelser betingelserne følgende henhold henvisning forbindelse anvendelse oplysning oplysninger oplysningerne indberetning behandling gældende offentliggørelse træder fastsættes almindelige virksomhed virksomheden virksomheder foranstaltninger gennemførelse uddannelse uddannelsen dokumentation skriftlig skriftligt afgørelse afgørelsen retning retningslinjer forpligtelser overensstemmelse nødvendige opfylder registrering ændring ændringer forskellige omfatter omfattet særlige enkelte indeholder indsendes samtidigt tidspunktet beslutning ansvarlig undtagelse lovgivning vedrørende godkendelse godkendelsen sikkerhed undersøgelse udarbejdes herunder''',
'nl':'''overeenkomstig vergunning vergunningen vergunninghouder burgemeester wethouders gemeenteraad gemeente verordening verordeningen bedoeld toepassing betrekking bepaalde bepalingen bepaling openbare werkzaamheden aanvraag aanvrager gegevens beslissing beschikking verplichtingen verplichting voorwaarden bevoegdheid schriftelijk schriftelijke bevoegd toegekend verleend bijzondere noodzakelijk rechtspersoon natuurlijke personen voorzieningen voorziening vastgesteld regeling besluit besluiten beslissing uitvoering ingevolge onverminderd opgenomen bedoeld krachtens behandeling termijn wijzigingen wijziging toelichting algemene afdeling kosten lidmaatschap eigenaar overeenkomst onderdeel gelegenheid belanghebbende uitsluitend inwerkingtreding omstandigheden toestemming veiligheid betrokken verboden uitgezonderd''',
'sv':'''trafikföreskrifter parkering parkeringsplats föreskrifter föreskriver trafikförordningen kommun gäller förbjudet vardagar fordon bestämmelser följande fordonstrafik sträckan sydvästra nordöstra körbanan körbanans riktning korsningen undantag kilometer hastighet angiven markerade föreskrift motsvarande upphör huvudled färdriktningen'''}
bad={};amb=set();target=set(' '.join(lex.values()).split())
for l,v in lex.items():
 for w in sorted(set(v.split())):
  for j in range(1,len(w)-2):
   for y,n in [(w[:j]+w[j+1]+w[j]+w[j+2:],100),(w[:j]+w[j+1:],92)]:
    if y in target or len(y)<7 or re.search(r'(.)\1\1',y):continue
    if y in bad and bad[y][:2]!=(l,w):amb.add(y)
    bad[y]=(l,w,n)
for y in amb:bad.pop(y)
pat=re.compile(r'\b(?:'+'|'.join(sorted(bad))+r')\b')
allow=set('''overenstemmelse fastættes bestemmeler virkomheden bestemmelerne komunalbestyrelsen bekendgørelse omfatet udannelse betingelerne overesstemmelse dokumenation bekentgørelse eneklte anvendlese godkendelen tidspuntet bekendtørelse forantaltninger bestemelse
inwerkintreding belsuit toepasing wetouders wehouders schriftlijk belangebbende pesonen uivoering bugemeester behadeling vergunninghoduer beplaing
rikning huvuded rikting kilomter trafikförodningen föreskifter markerde föeskrifter hastghet pakering trafikföreskifter trafikörordningen fordonstafik rktning riknting hastiget trafikförordingen parkring föreskirfter'''.split())
assert allow<=bad.keys(),allow-bad.keys()
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();z=m[0];k,w,n=bad[z]
  if k!=l or z not in allow or t.count(z)!=1:continue
  if re.search(r'[|\t#¦<>«»“”"\[\]]| {3}|\b(?:lees|vervangen|rettelse|ændres|udgår|ersätts|rättelse|läs|sic)\b',t[max(0,a-100):b+100],re.I):continue
  if not re.search(r'[a-zåäöøæé]{2,} $',t[:a]) or not re.match(r'(?: [a-zåäöøæé]{2}|[.,;](?: |$))',t[b:]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];tot=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l=lang[u[:2]];tot[l]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
 print(tot,collections.Counter(x[0][:2] for x in hits));json.dump(hits,open('hits.json','w'))
