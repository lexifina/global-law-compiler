import re
from decimal import Decimal
I=r'(?:wskaźnik\s+)?(?:nadziemn[aąej]+\s+)?(?:intensywno(?:ść|ści)\s+zabudowy|wysokość\s+(?:zabudowy|budynków|budynku)|powierzchni(?:a|ę)\s+(?:zabudowy|działki(?:\s+budowlanej)?))'
S=r'\s*[:–—-]?\s*'
N=r'(\d{1,5}(?:[,.]\d{1,5})?)[ \t]*(%|m(?:²| *2)?)?'
E=r'(?=\s*(?:[,;.](?!\d)|$))'
L=r'(minimaln[ayą]|maksymaln[ayą])'
J=r'\s*[,;]?\s*([a-z]|\d{1,2})\)\s*'
A=re.compile(r'(?m)^[ \t]{0,8}([a-z]|\d{1,2})\)\s*'+L+r'\s+('+I+')'+S+N+J+L+r'\s+('+I+')'+S+N+E,re.I)
B=re.compile(r'\b'+I+S+J+L+S+N+J+L+S+N+E,re.I)
def detect(t):
 for pat in [A,B]:
  pos=0
  while m:=pat.search(t,pos):
   pos=m.start()+1
   if pat==A:
    r,a,i,x,u,s,b,j,y,v=m.groups()
    if i.lower().split()!=j.lower().split():continue
   else:r,a,x,u,s,b,y,v=m.groups()
   if u!=v or r.isdigit()!=s.isdigit() or re.search(' {10}',m.group()):continue
   f=int if r.isdigit() else ord
   if f(s)!=f(r)+1:continue
   x,y=Decimal(x.replace(',','.')),Decimal(y.replace(',','.'))
   a,b=a[:3].lower(),b[:3].lower()
   yield m,(x!=y if a==b else (x>y if a=='min' else y>x))
