import re
si=re.compile(r'\(\s*S\.\s*I\.\s*(?:No\.?\s*(\d{1,4})\s+of\s+((?:19|20)\d\d)|((?:19|20)\d\d)\s*/\s*(\d{1,4}))\s*\)',re.I)
start=re.compile(r'(?:^|\bthe\s+)([A-Z][^;:\n]{4,220}?(?:Regulations|Order|Rules|Scheme|Directions|Notice),?\s*((?:19|20)\d\d))\s*$',re.M)
selfcite=re.compile(r'\b(?:This Order|These (?:Regulations|Rules)|This Scheme) may be cited as (?:the )?([^;:\n]{5,190}?(?:Regulations|Order|Rules|Scheme),?\s*((?:19|20)\d\d))\s*\.',re.I)
def norm(t):
 t=re.sub(r'^S\.\s*I\.\s*No\.?\s*\d+/\d+\s*[-–]\s*','',t,flags=re.I)
 return re.sub(r'[^a-z0-9]','',re.sub(r'^the\s+','',t.lower()))
def inspect(cc,t,title,lookup,stat):
 for m in si.finditer(t):
  n,y,b,d=m.groups();stat['si']+=1
  if (cc=='ie')!=bool(n):continue
  q=start.search(t[max(0,m.start()-260):m.start()]);
  if not q:continue
  key=norm(q[1]);hits=lookup.get((cc,key),set())
  if len(hits)!=1 or len(key)<18:continue
  target=next(iter(hits));year,num=target.split('/')[-2:];stat['linked']+=1
  if year==q[2]==(y or b) and int(num)!=int(n or d):
   yield 'number',target,t[m.start()-len(q[0]):m.end()]
 for m in selfcite.finditer(t):
  x=norm(m[1]);z=norm(title);stat['self']+=1
  if x[:-4]==z[:-4] and z[-4:].isdigit() and x!=z:yield 'self',None,m[0]
