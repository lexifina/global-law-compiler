# proof-id: pf-322c82942b5c
# not-a-proof: checks the stored record; no claim about a law
from pathlib import Path as P
import json,re,hashlib
records=list(map(json.loads,open('provenance.jsonl'))); assert len(records)==5
q=re.findall(r'^### Q(\d+)\. (.*?) · `(.*?)`.*?\n\n> (.*)$',P('report.md').read_text(),re.M);assert len(q)==35
norm=lambda t:' '.join(t.split())
for j,(f,indices) in enumerate([('k',range(35)),('k',range(35)),('extra',range(14)),('held',[5,10,11,12,13]),('entry_src',[0,1])]):
 r=records[j];m=P('model')/r['artefact']['file']; assert json.loads(m.read_text().splitlines()[0].split(': ',1)[1])==r
 res=json.loads(P('logs/'+m.stem+'.pf').read_text().splitlines()[-1]); assert res['ok'] and res['status']=='RESOLVED'
 lines=P('logs/'+f).read_text().splitlines();assert len(r['places'])==len(indices)
 for i,(v,n) in enumerate(zip(r['places'],indices)):
  a,t=json.loads(lines[n]);assert hashlib.sha256(t.encode()).hexdigest()==v['text_sha256']
  if j<2:
   num,k,key,text=q[i];assert (int(num),k,key)==(i+1,a,v['provision_key']) and norm(text) in norm(t)
 print(m,len(indices),'hashes and embedded record checked',res['status'])
print('35 extracts matched against both main records')
