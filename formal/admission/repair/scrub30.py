# Retire own out-of-scope scratch material. Only ID+digests retained.
from groups16 import *
from os import replace
P=('/lege/2026/162/','sri-lanka-northern-law/finance')
def pack(p):return map(json.loads,gzip.open(p+'.gz'))
d={r['key']:r['ref']['sha']for r in pack('refs16')if any(z in r['ref']['file']for z in P)}
ids={r['id']for r in pack('map16')if set(r.get('keys',[]))&set(d)}
sha=set(d.values());need(len(sha)==4 and len(ids)==9,'population')
need(not any(i in Path(p).read_text()for p in ['overlay16.json','overlay23.json','overlay28.json','proposal24.json']for i in ids),'affected')
G=groups()
if sys.argv[1:]==['scrub']:need({G[i]for i in ids}<=check('held30.locks')|check('safety30.locks'),'lock')
paths='input16 whole16 src16 read16 s23 surface23 s28 surface28 s30 read30'.split()
report=dict(ids=sorted(ids),sha=sorted(sha),files={})
for p in paths:
 f=Path(p+'.gz');raw=f.read_bytes();data=gzip.decompress(raw).splitlines(keepends=True)
 drop={j:H(b)for j,b in enumerate(data)if any(i.encode() in b for i in sha)}
 if sys.argv[1:]==['scrub']:
  need(len(drop)==(2 if p=='input16'else 4 if p.endswith('16')else 1),'n')
  filtered=gzip.compress(b''.join(b for j,b in enumerate(data)if j not in drop),mtime=0)
  t=Path(p+'.scrub');need(not t.exists(),'exists');t.write_bytes(filtered)
  report['files'][f.name]=dict(before=H(raw),after=H(filtered),removed=drop,kept=len(data)-len(drop))
 else:
  old=json.load(open('retire30.json'));need(old['ids']==sorted(ids)and old['sha']==sorted(sha)and not drop and H(raw)==old['files'][f.name]['after'],'retired')
if sys.argv[1:]==['scrub']:
 with open('retire30.json','x')as f:json.dump(report,f,indent=1)
 for p in paths:replace(p+'.scrub',p+'.gz')
print(len(ids),len(sha),len(paths))
