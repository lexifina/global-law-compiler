import re
from collections import defaultdict,Counter
words=lambda s:' '.join(re.findall(r"[a-z0-9]+",s.lower()))
rx=re.compile(r'(?i)(?<![\w-])section\s+(\d+[a-z]{0,3})\b(?:\s+of\s+(?:the\s+([^;\n]{2,95}?\bAct,?\s+\d{4})|(this Act)))?\s*\(([a-z][^()\n;]{10,145})\)')
def match(u,a,k,t,titles,heads,inv,C):
 for m in rx.finditer(t):
  num,title,self_,phrase=m.groups();n=num.lower();g=words(phrase);cc=u[:2];mode='outside' if title else 'inside'
  if len(g.split())<3 or re.match(r'(?i)\s+of\s+',t[m.end():]):continue
  C[mode]+=1
  if title:
   acts=titles[cc,words(title)]
   if len(acts)!=1:continue
   dest=next(iter(acts))
  elif u==cc and k=='acts' and not re.search(r'(?i)\b(insert|substitute|amend\w*|omit|principal Act)\b',t):dest=a
  else:continue
  C['bound '+mode]+=1
  correct=inv.get((cc,dest,g),set());actual=heads.get((cc,dest,n),[])
  if len(correct)!=1 or len(actual)!=1:continue
  C['resolved '+mode]+=1
  if n in correct:continue
  if g in actual[0] or actual[0] in g or len(actual[0])<5:continue
  C['conflict '+mode]+=1
  yield [m.start(),m.end(),dest,n,next(iter(correct)),g,actual[0]]
def qualified(u,a,t,k,h,D,H,I,S):
 for hit in match(u,a,k,h,D,H,I,S):
  s,e,d,n,r,g,other=hit
  if d==a or not n.isdecimal() or not r.isdecimal() or abs(int(n)-int(r))!=1:continue
  if len(g.split())<5 or len(H[u[:2],d,r])!=1:continue
  if ' of the ' not in ' '.join(h[s:e].lower().split()):continue
  yield [u,a,d,n,r,g,other,s,e]
