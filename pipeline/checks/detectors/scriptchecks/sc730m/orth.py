from lex import *
pat=re.compile(r'\b[a-zøæåäöõüšž]{7,}\b')
allow=set('''voimantuloa voimaatuloa ilmotettava noudatetava kirjalisesti järjestämiestä peusteella momentisa määräyket määrysten peruteella takoitetussa huomoon mometissa määrykset päätösen edelytykset valtioneuvoton
opplysinger gjenomføring besemmelser offenlige følgnede tilsvarede forvaltningloven bstemmelsene opplysingene
vatsavalt ettenähud käeolevas käeoleva isikandmete omavalituse taotuses nimetaud taotuse esitaud'''.split())
allow.update("vallavalituse omavalistuse vallavalitusele ettepanku vallavalitus vallvalitsuse linnavalituse kooseisu linnavalitusele linnavalitus sätetatud tähajaks vallvalitsus komisoni avadamist linnvolikogu kohustaud teegvuse arenukava sotsiaalhoolkande vallvolikogu nõetele veeblehel linnavalisuse sotisaalhoolekande avaldmist rahvastkuregistri vallavalistus hardusasutuse rahvatikuregistri lasteia sätesatud vormisatakse veebiehel vallavlitsus koustatud ettepaekul vallavalituses vastvõtmise teotsamiseks vallavalitssue vastuvõmise kehetuks linnavalisus linnavalisusele sotisaalosakonna".split())
assert allow<=bad.keys(),allow-bad.keys()
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();z=m[0];
  if z not in allow:continue
  k,w,n=bad[z]
  if k!=l or z not in allow or t.count(z)!=1:continue
  if re.search(r'[|\t#¦<>«»“”"\[\]]| {3}|\b(?:korjataan|oikaisu|rettelse|rettes|parandus|asendatakse|sic)\b',t[max(0,a-100):b+100],re.I):continue
  if not re.search(r'[a-zåäöøæéõüšž]{2,} $',t[:a]) or not re.match(r'(?: [a-zåäöøæéõüšž]{2}|[.,;](?: |$))',t[b:]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];tot=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l=lang[u[:2]];tot[l]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
 print(tot,collections.Counter(x[0][:2] for x in hits));json.dump(hits,open('hits.json','w'))
