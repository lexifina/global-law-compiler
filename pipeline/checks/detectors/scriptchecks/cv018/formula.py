import re,collections,json
DET='oth-brformula';VERSION='20261219.1'
# Portuguese templates: only edit the indicated lowercase corpus word.
templates=[('o prefeito municipal','prefeito'),('a prefeita municipal','prefeita'),('prefeito municipal de','municipal'),('prefeita municipal de','municipal'),('câmara municipal de','municipal'),('estado de santa catarina','catarina'),('no uso de suas atribuições','atribuições'),('no uso das atribuições','atribuições'),('atribuições legais que','legais'),('sanciono a seguinte lei','sanciono'),('a seguinte lei','seguinte'),('a seguinte resolução','seguinte'),('a seguinte lei complementar','complementar'),('câmara municipal aprovou','aprovou'),('lei orgânica do município','orgânica'),('lei orgânica municipal','orgânica'),('gabinete do prefeito','gabinete'),('o seguinte decreto','seguinte'),('sanciono e promulgo','promulgo'),('uso de suas atribuições legais','atribuições')]
def variants(w):
 for j,c in enumerate(w):
  if not c.isascii():continue
  yield w[:j]+w[j+1:],85
  yield w[:j]+c+w[j:],95
  if j and w[j-1].isascii() and c!=w[j-1]:yield w[:j-1]+c+w[j-1]+w[j+1:],100
V=collections.defaultdict(dict)
for template,word in templates:
 for v,score in variants(word):
  if v in {'prefeitos','prefeita','prefeito','legai','legas','legis','legais','aprovou','aprou','sancino'}:continue
  V[v][template.replace(word,v)]=score
rx=re.compile(r'\b(?:'+'|'.join(sorted(V))+r')\b')
def detect(t):
 s=t.lower()
 if len(t)!=len(s):return []
 out={}
 for m in rx.finditer(s):
  for phrase,score in V[m[0]].items():
   i=m.start()-phrase.index(m[0]);j=i+len(phrase)
   if i>=0 and s[i:j]==phrase and (i==0 or t[i-1] in ' \n\t,;:.(') and (j==len(t) or t[j] in ' \n\t,;:.)'):
    out[m.start()]=(i,t[i:j],score)
 return list(out.values())
if __name__=='__main__':
 pos=['O PREFIETO MUNICIPAL','a prefeitta municipal','Câmara Municpal de','sanciono a seguitne lei','no uso das atribuiçõess','Estado de Santa Catarinna','A seguinte Lei Complemenatr','Gabinte do Prefeito','lei orgância municipal','Câmara Municipal aprvoou']
 neg=[x.upper() for x,_ in templates]+['o presidente municipal','prefeito municipalidade de','a prefeita municipal','a seguinte legislação','a seguitne leira','não uso de suas atribuiçõess','a seguinte lei complementar','a lei orgânica dos municípios']
 d=dict(planted=len(pos),found=sum(len(detect(x))==1 for x in pos),controls=len(neg),controls_clear=sum(not detect(x) for x in neg));print(json.dumps(d));assert d['found']==len(pos) and d['controls_clear']==len(neg)
