from conflict import *
import hashlib,sys
patterns={'it':r'\b(legge) +(\d{1,2} +\w+) +(\d{4}),? +n\. *(\d+)\b','es':r'\b(ley|real decreto) +(\d+)/(\d{4}),? +de +(\d{1,2} de \w+)','pt':r'\b(decreto-lei|lei) +n[.º° ]+(\d+)/(\d{4}|\d{2}),? +de +(\d{1,2} de \w+)'}
def dates(c,t):
 for m in re.finditer(patterns[c],t.lower()):
  a,b,y,d=m.groups()
  if c=='it':d,b=b,d
  if re.search(r'(?:decreto[- ]|regional |auton[oó]mica |provinciale |costituzionale |regionale |org[aá]nica )$',t[:m.start()],re.I):continue
  if len(y)==2:y=('19' if int(y)>26 else '20')+y
  if not 1950<=int(y)<=2026:continue
  yield (c,a,b,y),d,m.start(),m.end()
def bounds(t):
 r=r'(?i)\b(?:non inferiore a|no inferior a|não inferior a|m[ií]nimo (?:di|de)) (\d{1,5}) (\w{3,16}) (?:e|y|ni|nem) (?:non superiore a|no superior a|não superior a|superior a|m[aá]ximo (?:di|de)) (\d{1,5}) \2\b'
 for m in re.finditer(r,t):yield int(m[1])>int(m[3])
def terms(t):
 for m in re.finditer(r'(?:^|\n|;)\s*(?:\(?\w{1,3}[.)]\s*)?[«“"]([^»”"\n]{2,60})[»”"]\s*(?:[:,–-]|si intende|significa)\s*([^;\n]{15,400})',t):yield norm(m[1]),norm(m[2])
def run():
 refs=collections.defaultdict(lambda:collections.defaultdict(set));defs=collections.defaultdict(set);hosts=collections.Counter();stats=collections.Counter()
 for z in map(json.loads,gzip.open('wide.gz')):
  if not z:break
  c,i,p,h,y,u,l,commit,sector,t=z;hosts[c,i,sector]+=1
  for k,d,lo,hi in dates(c,t):refs[k][d].add((i,p));stats[c,'citations']+=1
  if not sector:continue
  stats[c,'sector']+=1
  for k,v in terms(t):defs[c,i,k].add((p,v));stats[c,'def']+=1
  for v in bounds(t):stats[c,'bounds']+=1;stats[c,'inversions']+=v
 with open('inventory','w') as f:
  for (c,i,s),n in sorted(hosts.items()):print(c,i,int(s),n,file=f)
 print(stats,collections.Counter(c for c,i,s in hosts))
 for k,v in defs.items():
  if len({b for a,b in v})>1:print('def',k,sorted(p for p,w in v))
 for k,ds in refs.items():
  if len(ds)<2:continue
  counts={d:len({i for i,p in v}) for d,v in ds.items()};stats[k[0],'disagree']+=1
  if max(counts.values())<3:continue
  print('date',k,counts,[p for d,v in ds.items() if counts[d]==1 for i,p in sorted(v)][:3])
 print(stats)
if __name__=='__main__':run()
