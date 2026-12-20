import glob,hashlib,json,duckdb,re,unicodedata as U,pathlib,sys,collections
P=pathlib.Path;sha=lambda s:hashlib.sha256(s).hexdigest();strong={};fs={}; raw={}; entries=[]; norm=lambda s:re.sub(r'\W','',U.normalize('NFKC',s or '')).casefold()
def load(p):
 if p not in raw:raw[p]=P(p).read_bytes()
 return json.loads(raw[p])
for path in sorted(glob.glob('inbox/strong-*.json')):
 a=load(path);fn=P(path).stem;fs[fn]=sha(raw[path]);rows=[]
 for i,x in enumerate(a):
  assert x['key']==x['src']==x['tag'] and x['category'] in 'ABCDEF' and x['defence']=='refuted' and x['verified'] and not x['limited'] and x['official'] in ('page','copy') and x['first']==x['second']=='Y' and len({x[k].split(':')[0] for k in ('p','q','defender')})==3 and sha(x['words'].encode())==x['evidence'] and x['effect'] and x['target_checked'] and x['scope_checked']
  entries.append(x)
  if not any(fn.startswith(t)for t in sys.argv[1:]):continue
  tr,rc=(x[k]for k in ('trace','receipt'));paths=[v.split('#')[0]for v in (tr,rc)]
  assert all(re.match('^(?:../strong-[a-z-]+/|../../ast-scratch/strong-[a-z-]+/)strong-[a-z-]+-r[0-9]+.(?:receipt|trace).json$',p)for p in paths);t,r=[load(p)[i]for p in paths];rows.append([x,t,r,[sha(raw[p])for p in paths]])
 if rows:strong[fn]=rows
if len(entries)!=len({x['key']for x in entries}):print('duplicate tags',file=sys.stderr)
def intersects(a,b):
 f1,f2=norm(a['words']),norm(b['words']);p=norm(a['prov']);q=norm(b['prov']);return (p and p==q)or(min(len(f1),len(f2))>=9 and(f1 in f2 or f2 in f1)) or ((a['act']==b['act'] or a['url']==b['url']) and f1==f2)
def reconcile(group):
 for b in group:
  for a in entries:
   if a['cc']==b.get('cc') and a['key']!=b['key'] and intersects(a,b):print('overlap',a['tag'],b['key'],b.get('status','pending'),b['kind'],file=sys.stderr)
reconcile(entries)
if 'ledger' in sys.argv:
 q=duckdb.connect(config={'threads':1,'memory_limit':'550MB'});cc=sorted({x['cc']for x in entries});r=q.execute("select cc,act,prov,url,words,key,status,kind from 'ledger/all.parquet' where scope='law' and status not in ('flag') and cc in (select unnest(?))",[cc]);rows=[dict(zip([d[0]for d in r.description],b))for b in r.fetchall()];print('compared',len(entries),len(rows),cc,file=sys.stderr);reconcile(rows)
 for p in glob.glob('inbox/*.json'):
  if 'strong-' in p:continue
  a=load(p);
  if type(a)==list:reconcile([x for x in a if type(x)==dict and all(k in x for k in ('cc','key','act','prov','url','words')) and x.get('first')==x.get('second')=='Y'])
print(json.dumps([fs,strong],ensure_ascii=False))
