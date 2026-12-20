from pathlib import Path as P
import json,hashlib,random,sys,gzip,duckdb,collections,math
h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();jt=lambda f:json.loads(f.read_bytes());js=lambda f:[json.loads(l) for l in f.open()];n=sys.argv[1];r=P('../waves/coverage/certified');c=jt(r/(n+'.json'));d=P(c['evidence']);assert d.name==n and d.parent.name=='certify-text';assert h(r/(n+'.parquet'))==c['keys_sha256'];
for field,f in [('map','map.jsonl'),('freeze','freeze.json'),('draw','draw.jsonl'),('official','official.out'),('fill','fill.jsonl')]:assert c[field+'_sha256']==h(d/f),field
m=jt(d/'freeze.json');assert m['seed']==c['seed'];pop=[a['key'] for a in map(json.loads,gzip.open(d/'pop.gz'))];D=[x['key']for x in js(d/'draw.jsonl')];assert pop==sorted(set(pop)) and len(pop)==c['population'] and D==random.Random(c['seed']).sample(pop,c['sample']);O=js(d/'official.out');assert set(o['key'] for o in O)==set(D) and len(O)==len(D) and all(o['digest'] and o['same'] and o['hits']for o in O)
M=js(d/'map.jsonl');B={};join=collections.defaultdict(dict);packs=set();
for f in (d/'ballots').glob('*.tsv'):
 for l in f.read_text().splitlines():
  i,v,w=l.split('\t',2);assert i not in B and w;B[i]=f.stem,v
for f in js(d/'fill.jsonl'):
 assert f['old'] not in B; B[f['old']]=f['original'],f['verdict']
for z in M:
 k=z['key'];p,v=B.pop(z['id']);assert p==z['pack'] and (p,k)not in packs;packs.add((p,k));join[z['twin'],k][z['reading']]=v
assert not B and len(join)*2==len(M) and set(k for t,k in join if not t)==set(D)
V={a:v[1]+v[2]for a,v in join.items()};err=set(k for (t,k),v in V.items() if not t and v!='YY');ctrl=collections.Counter(v for (t,k),v in V.items()if t);assert ctrl==c['controls'];real=len(D)-len(err);N=len(D);p=real/N;z=1.959963984540054;l=(p+z*z/(2*N)-z*math.sqrt(p*(1-p)/N+z*z/(4*N*N)))/(1+z*z/N);print('sample real',N,real,'Wilson',l,'controls',ctrl,'ballots',len(M),'official hash records',len(O),file=sys.stderr);assert real==c['real'] and abs(l-c['low95'])<.0001 and l>=.98
q=duckdb.connect(config={'threads':1});keys={x[0]for x in q.execute(f"from '{r}/{n}.parquet' select key").fetchall()};assert len(keys)==c['keys'] and keys==set(pop)-err;print('retained',len(keys),'withheld',len(err),file=sys.stderr);print('\n'.join(pop))
