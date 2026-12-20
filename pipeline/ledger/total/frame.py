import time
from common import *
import random,duckdb,sys
from coherence import checked
manifest=checked()
q=duckdb.connect(config={'threads':1})
root=Path('../total-climb'); seed=sys.argv[1]; r=random.Random(seed); dest=root/(seed+'.draw.json'); assert not dest.exists()
lang={l:f for f,ll in {'Romance':'fr es it pt ro ca gl','Germanic':'sv en da nl de no nb nn is af','Slavic':'sr pl cs mk bs bg hr sk sl uk ru be','Semitic':'ar he mt','Baltic':'lt lv','Uralic':'et hu fi','Albanian':'sq','Hellenic':'el','Turkic':'tr az','Austronesian':'id ms'}.items() for l in ll.split()}
t="'ledger/all.parquet'"; col='key,kind,cc,lang,first,part,unit,detector,level'
sc=Path('../waves/coverage');v=json.loads((sc/'total.json').read_text());h=hashlib.sha256;cert=v['certified'];files=list(sorted((sc/'certified').glob('*.json')));assert len(cert['classes'])==len(files)
A=Path('ledger/all.parquet');stamp=A.stat().st_ino
assert time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime(A.stat().st_mtime))==v['ledger']
q.execute('create temp table tags(key varchar,cl varchar)');z=0;seals={}
for f,l in zip(files,cert['classes']):
 if not l.get('accepted'):continue
 raw=json.loads(f.read_bytes());assert raw['name']==l['name'];p=f.with_suffix('.parquet');seals[f.stem]=[h(t.read_bytes()).hexdigest()for t in (f,p)]
 q.execute(f"insert into tags select distinct key,? from '{p}' where key not in(select key from tags) and key in(select key from {t} where status in ('flag','once') and scope='law')",[f.stem]);z+=l['errors'];assert z==q.execute('select count(*) from tags').fetchone()[0]
assert z==cert['total']
a=q.execute(f"select {col},cl from {t} left join tags using(key) where scope='law' and (status in ('copy','official') or cl is not null) order by key").fetchall();assert A.stat().st_ino==stamp;col+=',cl';assert len(a)==len(set(x[0] for x in a)); n=len(a); r.shuffle(a)
a.sort(key=lambda x:(x[-1] or "",x[1],lang.get(x[3],x[3] or 'unknown'),x[4] or 'unknown'))
size=int(sys.argv[2]);u=r.randrange(n); b=[a[(u+j*n)//size] for j in range(size)]
out=dict(seed=seed,release=manifest,certseals=seals,ncert=z,N=n,size=size,t=now(),ledger=os.stat('ledger/all.parquet').st_mtime_ns,design='scope law only; including accepted certified class keys not individually counted; implicit strata by class, kind, family, first; sorted key then python Random(seed).shuffle then stable strata sort, random systematic start; inclusion probability size/N',start=u,frame_hash=hashlib.sha256(json.dumps(a).encode()).hexdigest(),draw=[dict(zip(col.split(','),x),family=lang.get(x[3],x[3])) for x in b])
checked(manifest,n-z)
if seed!="check":put(dest,out)
print(z,C.Counter(x[-1] for x in b))
print(n,len(b),C.Counter(x[1] for x in b),C.Counter(x[2] for x in b).most_common(3))
