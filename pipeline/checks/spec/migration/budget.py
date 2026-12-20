"""Count physical lines in this frozen syntax. No claims of minimality."""
import re,sys
from pathlib import Path as P
s=P('stage/new')
def need(b,msg):
 if not b:raise ValueError(msg)
def lines(m):return (s/(m+'.lean')).read_text().splitlines()
review='\n'.join(lines('MigrationReview'))
spec=re.findall('(?m)^#assert_spec_module (\\w+)$',review)
need(len(spec)==len(set(spec))==14,'definition files')
rows=[];totals={}
def row(kind,m,n):
 rows.append(f'{kind}\t{m}\t{n}\n');totals[kind]=totals.get(kind,0)+n
for m in spec:row('rules',m,len(lines(m)))
headers=0; units=[]; where=[]
for m in 'General Certificate Claim Dispatch Bridge Extra Path All'.split():
 m+='Theorems';unit=lines(m);keep=set();cmd=None;start=0
 for i,t in enumerate(unit,1):
  if t.startswith('theorem '):
   need(cmd==None,t);cmd=t.split()[1];start=i
  if cmd:
   keep.add(i)
   if ':=' in t:
    need(not re.search(r'\blet\b',' '.join(unit[start-1:i])),'ambiguous '+cmd)
    headers+=1;where.append(f'{m}\t{cmd}\t{start}\t{i}\n');cmd=None
  elif t and not t[0].isspace():
   need(t.split()[0] in ['import','open','namespace','end','omit','variable','--'],t);keep.add(i)
 need(cmd==None,m);row('claims-and-context',m,len(keep));units.append(m)
need(headers==125,headers)
need(set(p.stem for p in s.glob('*Theorems.lean'))==set(units+['DomainTheorems','WitnessTheorems']),'proof coverage')
for m in ['Audit','LiveAudit','MigrationReview']:row('audit',m,len(lines(m)))
row('comparison','Compare',len(P('Compare.lean').read_text().splitlines()))
for m in ['DomainTheorems','WitnessTheorems']:row('supplementary-tests',m,len(lines(m)))
for k,v in totals.items():rows.append(f'total\t{k}\t{v}\n')
for file,text in [('lines.tsv',''.join(rows)),('claims.tsv',''.join(where))]:
 path=P('stage')/file;path.write_text(text)
 if file=='lines.tsv':
  if sys.argv[1:]==['write']: P(file).write_text(text)
  else: need(text==P(file).read_text(),'review line budget')
print('headers',headers,totals)
