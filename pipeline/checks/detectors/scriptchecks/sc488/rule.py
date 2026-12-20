import re,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
N=r'[1-9][0-9]{0,3}[a-z]?'
HIST=re.compile(r'(?i)übergang|außer kraft|inkraft|in kraft|fassung|bisher|änderung|aufgehoben|weggefallen|kundmachung|vor dem|nach dem \d|\b(?:19|20)\d{2}\b|geltend|anzuwenden auf|Anm\.:|Anlage')
ref=re.compile(rf'(?<![\w§])(?:(?:§\s*|Art(?:ikel|\.)\s*)(?P<n>{N})\s+)?Abs(?:atz|\.)\s*(?P<p>{N})\b')
marker=re.compile(rf'(?m)^\(({N})\)\s*\(weggefallen\)\s*(?=^\({N}\)|\Z)')
atmark=re.compile(rf'(?m)^\(Anm\.: Abs\. ({N}) (?:aufgehoben|entfallen) durch [^\n]{{1,100}}/([12]\d{{3}})\)$')
def section(c,b,l):
 m=re.fullmatch(r'(?:§|Art\.)\s*('+N+r')',l or '')
 if c=='at':m=re.search(r'/par-0*('+N+r')\.md$',b)
 return m[1] if m else None
def ends(c,s,t):
 if c=='de':
  if t.strip()=='(weggefallen)':yield (s,None,t.strip())
  for m in marker.finditer(t):
   if len(re.findall(r'(?m)^\('+m[1]+r'\)',t))==1:yield s,m[1],m[0].strip()
 if c=='at':
  for m in atmark.finditer(t):
   if int(m[2])<=2025:yield s,m[1],m[0]
  m=re.fullmatch(rf'(?:§ {s}\. )?\(Anm\.: (?:§ {s} )?(?:aufgehoben|entfallen) durch [^\n]{{1,100}}/([12]\d{{3}})\)',t.strip())
  if m and int(m[1])<=2025:yield s,None,m[0]
 if c=='ch' and re.fullmatch(r'Aufgehoben\.?',t.strip()):yield s,None,t.strip()
def refs(s,t):
 for m in ref.finditer(t):
  a,b=m.span();left=t[max(0,a-110):a];right=t[b:b+120];n=m['n'] or s
  if not m['n'] and re.search(r'§|Art\.|Artikel|Abs\.|Absatz',left.split('\n')[-1]):continue
  if HIST.search(left+right) or re.search(r'§\s*$|\bbis\s*$',left):continue
  if not re.match(r'(?:[)]\.|[.;:)](?:\s|$)|$|\s+(?:ist|sind|wird|werden|gilt|gelten|findet|finden|darf|dürfen|bleibt|bleiben|muss|müssen|kann|können|hat|haben)\b)',right):continue
  if right.startswith('.') and re.match(r'\.\s*(?:des|der|[A-ZÄÖÜ]{2})',right):continue
  yield n,m['p'],m[0]
 for m in re.finditer(rf'(?<![§\w])§\s*({N})\b(?=\s+(?:gilt|gelten|ist|sind|findet|bleibt|wird|werden)\b|[);.]|$)',t):
  a,b=m.span();left=t[max(a-140,0):a];right=t[b:b+120]
  if m[1]==s or HIST.search(left+right) or re.search(r'§\s*$|\bbis\s*$',left):continue
  if right.startswith('.') and re.match(r'\.\s*(?:des|der|[A-ZÄÖÜ]{2})',right):continue
  if not re.search(r'(?:[Nn]ach|gemäß|von|im Sinne des|laut|durch|[.:(])\s*$',left) and not re.match(r'\s+(?:gilt|ist|findet|bleibt)\b',right):continue
  yield m[1],None,m[0]
