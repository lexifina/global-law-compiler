import re
N=r'([1-9]\d{0,3})(?:[°ºo])?(?![.-]\w)'
I=r'\s+de\s+(?:la\s+presente|esta|este|el\s+presente)\s+(ley|acuerdo|decreto|ordenanza|resolución)\b'
A=r'\bart[ií]culo'
patterns=[re.compile(p,re.I) for p in [A+r'\s+'+N+I,A+r's\s+'+N+r'\s+(?:al|a)\s+'+N+I,r'\b(anterior|siguiente)\s+art[ií]culo\s+'+N+I]]
def detect(t,k,end):
 if re.search(r'(?i)quedar[áa]|modif[ií]|adici[oó]n|sustit[uú]|[«»“”"]|transitori|anexo|der[oó]g',t):return
 for j,p in enumerate(patterns):
  for m in p.finditer(t):
   x=m.groups();a=int(x[j==2]);b=int(x[1]) if j==1 else None
   if (j==0 and a>end and (a%10 or a//10>end)) or (j==1 and end>=a>b) or (j==2 and a<=end and (a>=k if x[0].lower()=='anterior' else a<=k)):
    yield j,m.start(),m.end(),x[-1].lower()
