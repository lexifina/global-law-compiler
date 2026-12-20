import tarfile,json,gzip,io,collections as C,subprocess,hashlib,random,re
from pathlib import Path
import pyarrow.parquet as pq
random.seed(1659)
units={};rows=C.defaultdict(list);count=C.Counter();flags=C.Counter();wanted=C.defaultdict(dict);rpt=[]
with tarfile.open('packets/pilot.tar') as tar:
 for m in tar:
  if not m.isfile():continue
  p,u,f=Path(m.name).parts;key=p,u
  if f=='done.json':
   d=json.load(tar.extractfile(m));assert d['version']==json.load(open('packets/registry.json'))['release'];units[key]=d
   for k,l,q,n in d['counts']:count[q]+=n
  if f=='labels.gz':
   for line in gzip.decompress(tar.extractfile(m).read()).splitlines():
    a=json.loads(line);rows[a[2]].append((key,a));flags[a[2]]+=a[-1]
for l,rs in rows.items():
 for key,a in random.sample(rs,min(len(rs),60))+[r for r in rs if r[1][-1]]:
  wanted[key][a[0]]=a
print('units cpu provision n labels questions',len(units),sum(x['cpu'] for x in units.values()),sum(x['n'] for x in units.values()),sum(x['formal']['rows'] for x in units.values()),sum(map(len,rows.values())))
print(count);print(sorted((l,len(rs),flags[l]) for l,rs in rows.items()));print('raw',len(wanted),sum(map(len,wanted.values())),sum(units[k]['bytes'] for k in wanted),flush=True)
qs=[a for u in wanted.values() for a in u.values()];expected=[str(int(a[-1])) for a in qs];inp=''.join('1 '+' '.join(map(str,a[6]))+'\n' for a in qs)
xk=pq.ParquetFile('../kit/formal/proof_study.parquet').read().to_pylist();kit=C.Counter()
for x in xk:
 if x['test']!='numbering':continue
 a,ns=json.loads(x['locked'])['question']['claim']['data'];assert a==ns[0]==1;inp+='1 '+' '.join(map(str,ns))+'\n';expected.append(str(int(not x['expected'])));kit[x['split']]+=1
votes=subprocess.run(['bash','lean.sh'],input=inp,capture_output=True,text=True,check=True).stdout.splitlines();assert votes==expected,(len(votes),len(expected));print('lean',len(qs),'kit',kit,flush=True)
for key,need in wanted.items():
 d=units[key];ids={(a[3],a[4]):a for a in need.values()};p=Path('../../')/d['path']/'provisions.parquet'
 for b in pq.ParquetFile(p).iter_batches(columns=['act_id','prov_id','text'],use_threads=False):
  for j,(act,i) in enumerate(zip(b.column(0).to_pylist(),b.column(1).to_pylist())):
   if not (a:=ids.get((act,i))) or a[0] not in need:continue
   fp,k,l,_,_,starts,ns,style,bad=a;t=b.column(2)[j].as_py()
   if fp!=hashlib.blake2b(('\0'.join([d['cc'],k,l,act,i or '',t])).encode(),digest_size=16).hexdigest():continue
   tokens=[t[s:].lstrip(' \t').split(None,1)[0] for s in starts];assert all(s==0 or t[s-1]=='\n' for s in starts)
   assert tokens==[style[:-1]+str(n)+style[-1] for n in ns];assert ns==[int(re.sub(r'\D','',z)) for z in tokens]
   rpt.append(dict(lang=l,fp=fp,raw=' '.join(tokens),flag=bad));del need[fp]
  if not need:break
 assert not need,(key,len(need))
json.dump(rpt,open('pilot.audit.json','w'));print('raw confirmations',len(rpt));print('flags',C.Counter((r['lang'],r['raw']) for r in rpt if r['flag']).most_common(18))
