import gzip,json,collections,re
counts=collections.Counter();names={}
for f in ['second','relay']:
 text=gzip.open(f+'.log.gz','rt').read();by={}
 for block in re.split(r'(?m)^([^\n ]+\.lean)$',text)[1:]:
  if '\n'not in block:filename=block;continue
  clean=block.split('ATTACK')[0];r=re.findall(r"^'([^'\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",clean,re.M)
  for n,a in r:
   a=[s.strip()for s in a.split(',')if s.strip()];assert not set(a)-{'propext','Classical.choice','Quot.sound'};by[filename+':'+n.split('.')[-1]]=a
 names.update(by)
for x in json.load(open('lean.json')):counts[tuple(names[x['id']])]+=1
print(counts);json.dump(names,open('axioms.json','w'))
