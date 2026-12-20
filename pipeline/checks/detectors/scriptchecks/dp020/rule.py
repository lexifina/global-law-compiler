import re,datetime
D=r'ngày (\d{1,2}) tháng (\d{1,2}) năm (20[012]\d)\b'
I=r'(\d{1,3}/20[012]\d/NĐ-CP)'
header=re.compile(r'\bSố: *'+I+r'\s+Hà Nội, '+D)
cite=re.compile((r'\b[Nn]ghị định số '+I+' '+D).replace(' ',r'\s+'))
def parse(m):
 id,d,b,y=m.groups()
 try:return id,datetime.date(int(y),int(b),int(d)).isoformat()
 except ValueError:return None,None
def target(t,title):
 m=header.search(t[:1300]);
 if m:
  i,d=parse(m)
  if i and title.startswith('Nghị định số '+i+' ') and i.split('/')[1]==d[:4]:return i,d

def hits(t,idx):
 for m in cite.finditer(t):
  i,d=parse(m)
  if i not in idx or i.split('/')[1]!=d[:4]:continue
  g=idx[i]
  if g==d:yield i,d,m[0],True
  elif sum(x!=y for x,y in zip(d,g))==1 and t.count(m[0])==1:yield i,d,m[0],False
