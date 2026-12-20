from source32 import *
# Closed lexicon, intentionally no guessing outside identified shapes
N={}
def add(seq,i=1):
 for j,s in enumerate(seq.split(),i):N[s.replace('_',' ')]=j
add('un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix_sept dix_huit dix_neuf')
add('uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve')
add('واحد اثنان ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة عشرة أحد_عشر اثني_عشر')
for j,(fr,es) in enumerate(zip('vingt trente quarante cinquante soixante'.split(),'veinte treinta cuarenta cincuenta sesenta'.split()),2):
 N[fr]=N[es]=10*j
 for n in 'un deux trois quatre cinq six sept huit neuf'.split():
  for sep in ('-','-et-',' et ',' '):N[fr+sep+n]=j*10+N[n]
U={'jours':'day','días':'day','horas':'hour','mois':'month','meses':'month','ans':'year'}
W='|'.join(re.escape(k)for k in sorted(N,key=len,reverse=True));num=r'\(([0-9]+)\)'
quantity=re.compile(r'(?<![\w.-])(?:'+num+r' +)?('+W+r'|[0-9]+)(?: +'+num+r')? +('+'|'.join(U)+r')\b',re.I)
pair=re.compile(r'(?<![\w-])('+W+r') +'+num,re.I)
def scan(t):
 def span(m,k):
  a,b=m.span(k);return [len(t[:a].encode()),len(t[:b].encode()),H(m[k].encode())]
 def f(m,i):return {'loc':span(m,i),'value':int(m[i])if m[i].isascii() and m[i].isdigit()else N[m[i].lower()]}
 return dict(pairs=[[f(m,1),f(m,2)]for m in pair.finditer(t)],quantities=[dict(loc=span(m,0),numbers=[f(m,i) for i in range(1,4) if m[i]],unit=U[m[4].lower()]) for m in quantity.finditer(t)])
def doc():
 return {p:dict(sha=H(t.encode()),**scan(t))for p,t in texts()}
if __name__=='__main__':
 if 'first'in sys.argv:locks()
 a=doc();
 for p,q in a.items():print(Path(p).name,len(q['pairs']),[([o['value']for o in l['numbers']],l['unit'])for l in q['quantities']])
 if 'first'in sys.argv:json.dump(a,open('words32.json','x'),sort_keys=True)
 else:need(a==json.load(open('words32.json')),'changed')
