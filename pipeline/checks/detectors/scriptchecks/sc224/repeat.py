import re,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
lex={'lv':'noteikumi likumā pants kabineta tiesības iesniegumu informācija personas lēmumu kārtībā dokumentus paziņojumu', 'lt':'pareigas pirmininką pirmininkas straipsnio įstatymo įstatymas valstybės asmenys sprendimą nuostatos nustatyta dokumentus pranešimą teismas įstaigos','eu':'appropriate provisions communication specific designated assistance reference territory pursuant publication following relation including required existence chairman jurisdiction extension structure administrative physical notification commitment recipient enterprises applications identify feedingstuffs slaughter objective emissions proportionality fulfilling referenced controllers'}
repairs={};lang={};weights={}
for c,s in lex.items():
 for w in s.split():
  for j in range(1,len(w)-1):
   for x,k in [(w[:j]+w[j+1]+w[j]+w[j+2:],80),(w[:j]+w[j]+w[j:],90)]:
    if x==w or x in s.split() or x in ('entreprises','emmissions','fullfilling','committment','referrence','referrenced'):continue
    repairs[x]=w;lang[x]=c;weights[x]=k
pat=re.compile(r'(?<![\w/.-])[^\W\d_]{6,}(?![\w/-])')
def matches(t,u):
 return [(m.start(),m.end(),weights[m[0]]) for m in pat.finditer(t) if lang.get(m[0])==u]
