import re,sys,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r"(?<=[a-zéèàîçêû] )(?:(?P<cl>qu|l|d)['’] ?(?P=cl)['’](?=[a-zéèàîçêû])|(?P<f>de|la|le|les|des|et|pour|dans|à|du)(?P=f)(?= [a-zéèàîçêû])|(?P<ph>(?:de|à|dans|pour|sur|par|que|et|ou|selon|avec|en|au|du|les|des|la|le) (?:la|le|les|des|une?|au|du|cette?|ces|aux|son|sa|ses|tout|toute|tous|l['’][a-zàâçéèêëîïôûüœ]{3,25}|[a-zàâçéèêëîïôûüœ]{3,25})) (?P=ph)(?= [a-zéèàîçêû]))")
def matches(t,l):
 if l!='fr':return
 for m in pat.finditer(t):
  a,b=m.span();n=3 if m['cl'] else 2 if m['ph'] else 1
  if m["ph"] and (m["ph"].startswith(("et ","ou ")) or m["ph"] in ("au transporteur","de l'épreuve","de l'enseignement","de formateurs","de gestion","de l'employeur","de l'application","de professeurs","du service","du péage","du diplôme","de l'année","de renouvellement","de référent","de l'armée","de l'université","de manœuvre","de navire","de recharge","de l'offre")):continue
  if m['ph'] and (len(set(m['ph'].split()))<2 or m['ph'].endswith((' et',' ou',' que',' par',' sur',' pour',' dans',' avec',' aux'))):continue
  if min(a,len(t)-b)<7 or t.count(m[0])!=1 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  yield a,b,n
if __name__=='__main__':
 counts=collections.Counter();hits=[]
 for p in sys.argv[1:]:
  for line in gzip.open(p):
   u,commit,act,i,t=json.loads(line);counts[u]+=1
   for a,b,n in matches(t,'fr'):hits.append([u,commit,act,i,sha(t),a,b,n,t[a:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));print(collections.Counter(x[-1] for x in hits).most_common(30));json.dump(hits,open('hits.json','w'))
