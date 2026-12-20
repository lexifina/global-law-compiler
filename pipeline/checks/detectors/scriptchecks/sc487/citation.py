import re
pat=re.compile(r'\bAct,?\s+(\d{4})\s*\((?:No\.?\s*(\d+)\s+of\s+\1|c\.\s*(\d+)|\1\s+No\.?\s*(\d+))\)')
def norm(t):return re.sub(r'[^a-z0-9]','',' '.join(t.lower().split()).removeprefix('the '))
def calls(cc,t):
 for m in pat.finditer(t):
  n=dict(ie=m[2],gb=m[3],nz=m[4])[cc]
  if not n or '## History' in t[:m.start()]:continue
  left=t[t.rfind('\n',0,m.start())+1:m.start()]
  start=re.split(r'\bthe[ \t]+',left)[-1] if re.search(r'\bthe[ \t]+',left) else re.sub(r'^\s*#{0,6}\s*','',left)
  if len(start)>180 or not re.match('[A-Z]',start):continue
  s=start+m[0];yield norm(s[:s.rfind('(')]),int(n),s

def check(cc,t,title,num):
 for key,n,s in calls(cc,t):
  if key==norm(title) and n!=num:yield s
