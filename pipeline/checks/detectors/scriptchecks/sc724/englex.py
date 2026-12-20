import re,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
words='the this that these those under section subsection paragraph chapter schedule article clause regulation provided provides specified pursuant required prescribed entitled accordance person persons authority application department minister commission committee council shall must should which where subject unless except applies applicable provisions following referred respect purposes period notice order within before after between means written permitted approval authorised authorized appointment established requirements including conditions responsibility information notwithstanding appropriate necessary changes effect effective legislative administrative municipality government regulations determination agreement decision subsection immediately preceding limitation amendments offence offense certificate license licence accordance director public general statement members'.split()
d={};score={}
for w in words:
 for i in range(len(w)-1):
  x=w[:i]+w[i+1]+w[i]+w[i+2:]
  if x!=w and x not in ('teh','het','form','trail','tahts','tit','tihs','sue','thier'):d[x]=w;score[x]=100
for a in 'of in for under with by to from on and or if as at than into within after before against without shall must may is are be that which includes means where this any each such no not section subsection paragraph'.split():
 for b in 'the this that these those any such each which whom other means provisions shall must not section subsection paragraph person applicable following prescribed purposes accordance respect provided required'.split():
  if a==b or a+b in ('into','notwithstanding','another','orother','bytheway','forth','whereof','inshall','isnot','withthee'):continue
  d[a+b]=a+' '+b;score[a+b]=90
for x in ("inapplicable","ministre"):d.pop(x);score.pop(x)
rx=re.compile('[a-z]{3,}',re.ASCII)
def matches(t,l):
 if l!='en':return
 for m in rx.finditer(t):
  x=m[0];a,b=m.span()
  if x in d and a and t[a-1]==' ' and t[b:b+1]==' ' and re.search('[a-z] $',t[max(0,a-25):a]) and re.match(' [a-z]',t[b:b+25]):yield a,b,score[x]
