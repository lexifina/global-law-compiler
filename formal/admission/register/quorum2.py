"""Hostile boundary probes. Read ONLY test copies. Construct per-section English inputs."""
from pathlib import Path as P
import hashlib,re,json,sys,collections
D=P('compose');sys.path.insert(0,str(D));from run import solve
text=(D/'review3/X03.txt').read_text().split('\n',1)[1].rstrip('\n');src=hashlib.sha256(text.encode()).hexdigest()
assert src in (D/'match.before').read_text()
pp=dict(re.findall(r'^sec:(\w+) (.+?)(?=\nsec:\w+ |\Z)',text,re.M|re.S))
assert len(pp)>10
base='not less than 6 but not more than 12 other persons'
assert pp['7'].count(base)==1
assert sum(v.count('Council is 6 members') for v in pp.values())==1
probes=[]
for wording in ['at least 6 but no more than 12 other persons','at least 6, but not more than 12 other persons','not less than 6 nor more than 12 other persons','at least 6 up to a maximum of 12 other persons','not less than 6 or more than 12 other persons','at least 6 to a maximum of 12 other persons','at least 6 other persons but not more than 12','not fewer than 6 and no more than 12 other persons']:
 for q in (17,18,19,20):
  a=dict(title='Ngee Ann Polytechnic Act 1967',lang='en',pp=[dict(prov_id='sec:'+i,text=v.replace(base,wording).replace('Council is 6 members',f'Council is {q} members'))for i,v in pp.items()]);p,r,_,_=solve(a)
  pairs=[(z['question'].kind,z['positive']['result'])for z in r];assert len(dict(pairs))==len(pairs);z=dict(pairs)
  cross=any(k>=q for k in range(12,19));tie=any(k>=q and k%2==0 for k in range(12,19));expect=['sat'if b else 'unsat'for b in (cross,tie)]
  got=[z.get(k,'?')for k in ('cross','turnout')];grade='open'if '?'in got else 'match'if got==expect else 'wrong'
  e=[str(x.op)+str(x.value) for x in p.atoms.values()if x.kind=='number'and 'item e' in str(x.var)]
  probes.append(dict(wording=wording,q=q,expect=expect,got=got,grade=grade,upper_item=e))
r=dict(src=src,files={k.name:hashlib.sha256(k.read_bytes()).hexdigest() for k in D.glob('*.py')},probes=probes)
P('proofs/register/quorum2.json').write_text(json.dumps(r,indent=1));print(collections.Counter(z['grade']for z in probes));print(probes[2])
