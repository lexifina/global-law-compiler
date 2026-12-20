import re,json,hashlib,sys,gzip,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
word='[a-zäöåæøõšž]{1,38}'
pat=re.compile(r'(?<=[a-zäöåæøõšž] )('+word+'(?: '+word+r'){0,4}) {1,2}\1(?= [a-zäöåæøõšž])')
triple=re.compile(r'\b[a-zäöåæøõšž]{2,}([bcdfghjklmnprstvw])\1\1[a-zäöåæøõšž]{2,}\b')
lang=dict(nl='nl',dk='da',se='sv')
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();w=m[1].split();n=len(w)
  if len(set(w))!=n or min(a,len(t)-b)<7 or t.count(m[0])!=1:continue
  if re.search(r'[|\t#¦]| {3}|\b(?:litra|punkt|klasse|bilag|led|del|grupp|bokstav|kategori|afsnit|artikel|onderdeel|groep)\b',t[max(0,a-36):b+22],re.I):continue
  if n==1:
   if l not in ('da','sv') or w!=['i'] or re.search(r'\b[a-z]\b.{0,24}$',t[:a]) or re.match(r' [a-z]\b',t[b:]):continue
   if re.match(r" (?:te|alt|perioden|forvejen|dag|en|et|den|det|de|samband|stället|fråga|övrigt|loven|henhold|sverige)\b",t[b:]) or re.search(r"\b(?:deltaget|deltager|medvirker|indgår|deltar|ingår|deltog|prøve|med|del|udfyldt|samtykke)$",t[:a].strip()):continue
  elif l=='nl':
   if set(w)&{'en','of','dan','tussen'}:continue
   if w[0] in ("de","het","een","dag","archief") or set(w)&{"tijd","bespreking","oever","archief","order","betaling","zee"} or w[-1] in ("de","het"):continue
   if n==2 and (w[-1] in ('een','de','het','dat','die') or w[0] in ('de','het','een','dat','die')):continue
   if not set(w)&set('als bedoeld op grond van in de het een aan te met niet wordt worden is kan moet door bij voor waaruit overeenkomstig'.split()):continue
  else:
   if set(w)&{'og','eller','samt','och','som','tilskud','lov','lag','mellan','mellem'}:continue
   if not set(w)&set('skal ska må får ikke inte at att være være gælder gäller kan har er är til till ved efter på enligt for för der det sig'.split()):continue
   if w[-1] in ('den','det','de','en','et','ett'):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];runs=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line)
  for a,b,n in matches(t,lang[u[:2]]):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
  for m in triple.finditer(t):runs[u[:2]]+=1
 print('internal triples excluded',runs,'hits',collections.Counter((x[0][:2],x[-2]) for x in hits));json.dump(hits,open('hits.json','w'))
