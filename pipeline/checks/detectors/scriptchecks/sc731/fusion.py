import re,sys,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
rows={
'pl':'''w sprawie zakresie związku przypadku drodze terminie okresie celu trybie ramach czasie formie sposób postaci wysokości szczególności dniu roku latach rozumieniu miejscu ustawie części stosunku ciągu sprawach sytuacji razie granicach
na podstawie terenie rzecz okres czas zasadach wniosek obszarze dzień mocy celu
z dnia dniem tytułu zakresu uwagi powodu urzędu wyjątkiem zachowaniem budżetu
do dnia spraw czasu końca wysokości wiadomości
od dnia daty początku
po upływie dniu
bez względu
lub w do na od przez
oraz w do na od przez''',
'cs':'''v případě souladu rámci oblasti době rozsahu průběhu roce souvislosti místě řízení případech zákoně obci platnost účinnost
na základě území dobu žádost účely
s účinností výjimkou ohledem tím
z důvodu hlediska
ke dni
do konce doby dne
ode dne
od roku data
ve znění smyslu věci výši lhůtě
nebo podle při pro mezi''',
'sk':'''v prípade súlade rámci oblasti čase rozsahu priebehu roku súvislosti mieste konaní prípadoch zákone obci platnosti
na základe území dobu žiadosť účely
s účinnosťou výnimkou ohľadom tým
z dôvodu hľadiska
ku dňu
do konca doby dňa
odo dňa
od roku dátumu
vo výške veci vzťahu
alebo podľa pri pre medzi'''}
words={l:{x+y:(x,y) for line in lines.splitlines() for x,*rest in [line.split()] for y in rest if len(x+y)>=5} for l,lines in rows.items()}
for l,z in [("cs","dokonce"),("sk","súčinnosťou"),("pl","wrazie")]:del words[l][z]
patterns={l:re.compile(r'\b(?:'+'|'.join(sorted(d))+r')\b',re.I) for l,d in words.items()}
def matches(t,l):
 if l not in words:return []
 out=[]
 for m in patterns[l].finditer(t):
  z=m[0];x,y=words[l][z.lower()]
  if not z[1:].islower() or re.search(r'[/@#-]$',t[:m.start()]) or re.match(r'[/@-]',t[m.end():]):continue
  out.append((*m.span(),100 if len(z)>=8 else 90 if len(z)>=6 else 75))
 return out
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line); l='cs' if u.startswith('cz') else u[:2]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),freq.most_common(24));json.dump(hits,open('hits.json','w'))
