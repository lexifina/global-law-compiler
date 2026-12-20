import re,sys,json,gzip,hashlib,collections
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
alpha=dict(hu='a-záéíóöőúüű',ro='a-zăâîșțşţ',bg='а-яѝ')
terms=dict(hu='a az és vagy hogy kell be nem is annak mint illetve azzal ha ezen vagy azonos szerinti alapján részére lehet csak e',bg='в с и на за от до по при като или да се не към със във са чрез без съгласно между',ro='de la în cu pe şi și sau se prin din pentru care că este nu va al ale după între întru dacă la un o a')
def pattern(l):
 w='['+alpha[l]+']'; lead='|'.join(dict.fromkeys(terms[l].split()))
 return re.compile(fr'(?<={w} )((?:{lead})(?: {w}{{1,32}}){{0,4}})([ \u00a0]{{1,2}})\1(?= {w}{{2}})')
rx={l:pattern(l) for l in terms}
base=re.compile(r'(?<!\w)([^\W\d_]{2,35})\s\1(?!\w)',re.I)
units=dict(bg='на|от|за|по|при|или|като|съгласно|между|трябва|следва|може|които|когато',hu='hogy|vagy|illetve|kell|szerint|alapján|esetén|valamint|részére|továbbá',ro='de|din|prin|pentru|în|sau|care|este|privind|conform|potrivit|trebuie|asupra|către')
fused={l:re.compile('(?<=['+alpha[l]+'] )('+units[l]+r')\1(?= ['+alpha[l]+']{2})') for l in terms}
# Ordinary inflectional endings and common administrative stems. No mixed-script words.
ends=dict(bg='(?:циии|риии|сиии|гиии|ннн(?:а|и|ия|ите|ата|ото|о|ост|ости)|сттта)',hu='(?:ttt(?:a|e|ak|ek|ák|ék)?|ssság|nnnak|nnnek|lllás|zzzák|bbb(?:an|en)?)',ro='(?:țțție|nnn(?:e|a|ă|i)|ttt(?:e|a|ă|i)|rrre|lllor|sssă|cccă|dddă|mmmă)')
triple={l:re.compile(r'(?<![\w./-])['+alpha[l].upper()+alpha[l]+']['+alpha[l]+']{2,26}'+v+r'(?![\w/-])') for l,v in ends.items()}
def extra(t,l):
 for m in triple[l].finditer(t):
  a,b=m.span();z=m[0]
  if len(set(z.lower()))<4 or t.count(z)!=1:continue
  if re.search(r'[|\t\f│¦‖#@]|\S {3,}\S',t[max(0,a-45):b+45]):continue
  yield a,b,-1

def matches(t,l):
 yield from extra(t,l)
 for m in fused[l].finditer(t):
  a,b=m.span()
  if min(a,len(t)-b)>=6 and t.count(m[0])==1 and not re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):yield a,b,0

 for m in rx[l].finditer(t):
  a,b=m.span();words=m[1].split();n=len(words)
  if len(set(words))<n or base.search(m[0]) or t.count(m[0])!=1:continue
  if n==1:
   if l=='hu' or (l=='ro' and (m[1] not in 'de în prin pentru din cu pe şi și sau la'.split())):continue
   if re.search(r'(?i)\b(?:букв[аи]|точка|подточка|litera|lit|[абгдежз])\b.{0,55}$',t[max(0,a-70):a]):continue
  if n>1 and (max(map(len,words))<2 or words[-1] in 'и vagy és sau şi și или'.split()):continue
  if min(a,len(t)-b)<6 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  yield a,b,n
if __name__=='__main__':
 counts=collections.Counter();hits=[]
 for p in sys.argv[1:]:
  for line in gzip.open(p):
   u,h,act,i,t=json.loads(line);counts[u]+=1
   for a,b,n in matches(t,u):hits.append([u,h,act,i,sha(t),a,b,n,t[a:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));json.dump(hits,open('hits.json','w'));json.dump(counts,open('counts.json','w'))
