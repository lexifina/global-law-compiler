from eur import ts,sha
import json
results={}
for art in ['4','6','7','8','9','11','12']:
 t=ts[art];s=t.encode();d=results[art]={'hash':sha(s),'quotes':{}}
 for i,a in enumerate(t.splitlines()):
  if art=='8' and i>6:break
  if art=='4' and i<3:continue
  b=a.encode();assert s.count(b)==1,(art,i);l=s.index(b); d['quotes'][i]=dict(start=l,stop=l+len(b),sha=sha(b),text=a)
print(json.dumps(results,ensure_ascii=False,indent=1))
