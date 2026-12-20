import re,hashlib
def H(b):return hashlib.sha256(b).hexdigest()
num=r'(?:n(?:[uú]mero|[.°ºo˚\s]*))?\s*(\d{3,5})\b(?![-/]\d)'
ids={'ph':r'\b(Republic\s+Act|Presidential\s+Decree)\s+No\.?\s*(\d{1,5})\b','pe':r'\b(Decreto\s+Legislativo|Decreto\s+Ley|Ley)\s+'+num,'co':r'\b(Ley)\s+'+num+r'\s+de\s+((?:19|20)\d\d)\b'}
def detect(c,t):
 res=[]
 for m in re.finditer(ids[c],t,re.I):
  a=t[:m.start()];b=t[m.end():];key=' '.join(m[1].lower().split())+':'+str(int(m[2]))+(':'+m[3] if c=='co' else '')
  if c=='ph':
   if re.search(r'(?i)\b(?:of|under|to|in|amending|except|from)\s*$',a):end=False
   else:end=re.match(r'(?is)(?:,?\s+as amended,?)?\s+is\s+(?:hereby\s+)?repealed\s*[.]',b)
   if end:res.append(('end',key,t[m.start():m.end()+end.end()]))
   elif re.search(r'(?i)\b(under|pursuant to|in accordance with|subject to|provided in|governed by|of)\s*$',a) and not re.search(r'(?i)repeal|hereby amended|previous|formerly|prior to|preamble|whereas|effectivity|enactment|ratifi|expired|originally',t):res.append(('host',key,m[0]))
  else:
   if re.search(r'(?i)decreto\s*$',a):continue
   end=re.search(r'(?i)\b(?:der[óo]ga(?:n?se|da|se)?|der[óo]gue(?:n)?se|queda\s+derogada|se\s+deroga)\s+(?:expresamente\s+)?(?:la\s+)?$',a)
   if end and not re.search(r'(?i)salvo|except|parcial|part[ei]|mantiene|vigente hasta|opong|a partir|una vez|en lo que|cuando|en cuanto|incompatib',t):res.append(('end',key,t[end.start():m.end()]))
   elif not re.search(r'(?i)derog|modif[ií]|sustit[uú]|anterior|transitori|promulga|entrada en vig|considerando|publicad|mediante|fue |hist[oó]ric|vigencia de|hasta el|plazo vencido',t) and re.search(r'(?i)\b(?:en|por|de|según|conforme a|a)\s+(?:(?:la|el)\s+)?$',a):res.append(('host',key,m[0]))
 return res
def titles(c,t):
 for m in re.finditer(ids[c],t,re.I):
  if re.search(r'(?i)decreto\s*$',t[:m.start()]):continue
  x=re.match(r'''(?is)\s*,?\s*(?:(?:as amended,?\s+)?(?:otherwise\s+)?(?:entitled|known as|denominated|titled)\s*[:,-]?\s*)?["“«'‘]?((?:an act\b|the\b|por (?:la|el) cual\b|ley\b|decreto legislativo\b|que\b)[^"”»’;.\n]{14,330})''',t[m.end():])
  if x:yield ' '.join(m[1].lower().split()),int(m[2]),re.sub(r'\W+',' ',x[1].lower()).strip(),t[m.start():m.end()+x.end()]
def near(a,b):
 x,y=str(a),str(b);d=[i for i,(j,k) in enumerate(zip(x,y)) if j!=k]
 return len(x)==len(y) and (len(d)==1 or (len(d)==2 and x[d[0]]==y[d[1]] and x[d[1]]==y[d[0]]))
def eligible(name):return len(name)>=17 and not re.search(' (?:de|la|el|las|los|y|del|para|que|en|of|the|a|por|siguientes|dispone|establece|crea|regula)$',name)
def check(t,r,x):
 kind,a,b=x['target'].split(':');n=int(a if r=='host' else b)
 return near(a,b) and eligible(x['title']) and len(x['support'])>=3 and (kind,n,x['title'],x[r]['w']) in titles(x[r]['cc'],t)
