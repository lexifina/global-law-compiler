import sys,json,re
A=json.load(open('broad.review'))
for k in sys.argv[1:]:
 print(k)
 for i,d in enumerate(A[k] if k!='auth' else json.load(open('authority.review'))):
  x=d['evidence'];p=d['position'];s=d['words']
  if k=='auth':s=x[p:p+d['until']-d['a']]+' -> '+str(d.get('target',''))
  if k=='na-07':s=x[max(0,p-19):p+len(s)+20]
  if k=='na-16':s=d['title'][:95]+' '+s[:45]
  print(i,d['cc'],re.sub(r'\s+',' ',s)[:210])
