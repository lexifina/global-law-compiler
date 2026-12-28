# proof-id: pf-fb13392226ea
# not-a-proof: compares stored quotations with the collection; no claim about a law
import json,hashlib
p=json.loads(open('provenance.jsonl').readline())['places']
s=open('report.md').read().split('\n### Q1.')[0].replace('p:PLACE15',p[15]['provision_key']).rstrip()+'\n'
assert len(p)==35
for i,(l,v) in enumerate(zip(open('logs/k'),p)):
 a,t=json.loads(l);assert hashlib.sha256(t.encode()).hexdigest()==v['text_sha256']
 if i==0:t=t.split('\n2.')[0]
 if i==2:t=t[t.index('1-bis.'):t.index('1-ter.')]
 if i==9:t=t[t.index('Per i minorenni'):]
 if i==10:t=t[t.index('Application of Part III 5 .'):t.index('Regulations 12 .')]
 if i==12:t=t.split('- (b)')[0]
 if i==14:t=t.split('Note all')[0]
 if i>=26:t=t[:430].rsplit(" ",1)[0] if len(t)>430 else t
 s+=f"\n### Q{i+1}. {a} · `{v['provision_key']}`"+(' (PacLII mirror only)' if i==10 else ' (supplementary held text; not relied on as official)' if i>=26 else '')+'\n\n> '+' '.join(t.split())+'\n'
open('report.md','w').write(s)
