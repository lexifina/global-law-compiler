from eur import ts,sha
import json
results={}
for art,lines in [('4',[3,4,6,7,8,9]),('8',range(31))]:
 t=ts[art];s=t.encode();d=results[art]={'hash':sha(s),'quotes':{}}
 for i in lines:
  if i==14:continue
  a=t.splitlines()[i]
  if (art,i)==('4',3):a=a[a.index("(c) 'driver'"):]
  b=a.encode();assert s.count(b)==1,(art,i);l=s.index(b); d['quotes'][i]=dict(start=l,stop=l+len(b),sha=sha(b),text=a)
print(json.dumps(results,ensure_ascii=False,indent=1))
