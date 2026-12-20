"""Non-content path shapes, dev units only, bounded prefix."""
import json,gzip,re,sys,os,time
from pathlib import Path
from collections import Counter as C
keys=json.load(open('keys.json'));plans=sorted(set(tuple(x[2:5]) for x in keys));out={};selected=set(sys.argv[1:]);r=re.compile('(?i)^(art|sec|par|pt|cl|chap|item|s|sub|rule|reg|ss|article|section|§|chapter|part|schedule|subsec|subsection|paragraph|articolo|abs|al|r|para)?[:_.-]?([a-z]?[0-9]{1,7}[a-z]?|[a-z]|[0-9]{1,6}[-.][0-9]{1,6})$')
def shape(s):
 if not isinstance(s,str) or not (m:=r.fullmatch(s)):return 'other'
 return (m[1] or '')+':'+re.sub('[a-zA-Z]','a',re.sub('[0-9]+','#',m[2]))
for b,p,u in plans:
 if selected and u not in selected:continue
 while os.getloadavg()[0]>=87.5:time.sleep(5)
 z=C();length=C();start=C();path=Path('../broad/results')/b/p/u/'facts.gz'
 with gzip.open(path) as f:
  for i,line in enumerate(f):
   if i>=6000 or line[36:39]==b'"C"':break
   a=json.loads(line);pr=a[6] or [];z['/'.join(shape(s) for s in pr[:4])]+=1;length[len(pr)]+=1
 print(b,p,u,i,z.most_common(4))
