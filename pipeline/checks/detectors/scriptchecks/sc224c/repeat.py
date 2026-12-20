import re,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
lex={'lv':'pašvaldības saistošajiem personai valstspilsētas pilsētas piešķiršanu sniedzējam izmantot pārvalde daudzdzīvokļu komercuzskaites rakstveida ekspluatācijas notekūdeņus plāksnes būvprojektā nepieciešamā pabalstus detālplānojuma konstrukciju arhitektūras aprēķinu detālplānojumu piesārņojumu lokālplānojumā'}
allowed=set('pašvaldībs saistošajim pesonai valstspilētas pilētas piešķišanu snidzējam izmatot pārvlade daudzzīvokļu komeruzskaites komercuzkaites raksveida eksplutācijas notekūdņus plākses būvrojektā neieciešamā pabalstsu detāplānojuma kontrukciju ahitektūras apērķinu detālpānojumu piesāņojumu lokāplānojumā'.split())
repairs={};lang={};weights={}
for w in lex['lv'].split():
 for j in range(1,len(w)-1):
  for x,k in [(w[:j]+w[j+1]+w[j]+w[j+2:],90),(w[:j]+w[j+1:],80)]:
   if x in allowed:
    repairs[x]=w;lang[x]='lv';weights[x]=k
assert repairs.keys()==allowed
pat=re.compile(r'(?<![\w/.-])[^\W\d_]{6,}(?![\w/-])')
def matches(t,u):
 return [(m.start(),m.end(),weights[m[0]]) for m in pat.finditer(t) if lang.get(m[0])==u]
