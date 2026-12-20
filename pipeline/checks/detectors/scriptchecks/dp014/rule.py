import re
space=r'[\s,]+'
year=r'((?:19|20)\d\d)'
rx=re.compile(r'\bAct'+space+year+r'\s*\(\s*No\.?\s*(\d{1,3})\s+of\s+'+year+r'\s*\)',re.I)
alias=re.compile(r'[“"](?:the )?Act of '+year+r'[”"]\s+means\s+the\s+([\w() ,\-]{3,90}? Act)'+space+year+r'\b',re.I)
def norm(s):return re.sub(r'[^\w]+',' ',s.lower()).strip()
def hits(t,idx):
 for m in rx.finditer(t):
  y,n,z=map(int,m.groups());pre=t[max(0,m.start()-180):m.start()];words=list(re.finditer(r'\w+',pre));choices=[]
  for x in words:
   if not re.search(r'(?i)\bthe\s+$',pre[:x.start()]):continue
   k=(norm(pre[x.start():]+'Act'),y)
   if k in idx:choices.append((k,pre[x.start():]+m[0]))
  if len(choices)==1:
   k,w=choices[0];b,p=idx[k];yield ('match' if (p,y)==(n,z) else 'number',w,b,n,z,p,y)
 for m in alias.finditer(t):
  n,s,y=m.groups();k=norm(s),int(y)
  if k in idx and n!=y:yield ('alias',m[0],idx[k][0],None,int(n),idx[k][1],int(y))
