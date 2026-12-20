from common import *
from admit import take,decide
import duckdb,sys
P=Path('../total-climb');file=sys.argv[1];ext=file.startswith('ext');assert re.fullmatch('(tc|ext)[0-9]{2}.json',file)
f=P/file; dest=Path('inbox')/file;assert not dest.exists();v,info=take(f,ext);print(info)
keys={x['key']for x in v};src={x['src']for x in v};p={x['p']for x in v};b={x['q']for x in v if x['q']};assert len(keys)==len(src)==len(v) and not p&b
for old in list(Path('inbox').glob('tc[0-9][0-9].json'))+list(Path('inbox').glob('ext[0-9][0-9].json')):
 for x in json.load(open(old)):assert x['key'] not in keys and x['src'] not in src and not {x['p'],x.get('q')}&(p|b)
assert all((r['second']not in ('N','Y') or r['first']not in ('N','Y')or r['second']==r['first']or r['conflict']) for r in v)
if not ext:
 q=duckdb.connect(config={'threads':1,'memory_limit':'1200MB'});a=q.execute("select key,status,kind,sha256(words),scope,ambiguous,checked from 'ledger/all.parquet' where key in (select unnest(?))",[list(keys)]).fetchall(); assert len(a)==len(keys)
 d={k:t for k,*t in a};t=C.Counter();log=[]
 for x in v:
  r,st=decide(x,d[x['key']]);assert r not in ('changed','missing','opposed'),(x['key'],r);t[x['kind'],r]+=1;log.append([x['key'],x['kind'],r,st])
  if st=='copy':assert x['kind']not in ('List numbering','Dead references') and x['status_before'] in (('attested',) if file=='tc02.json' else ('once','unsettled','flag'))
 print(t);put(P/(file+'.preview'),log)
else:
 for r in v:assert r['kind']!='List numbering' and r['trace'] and r['tag'] and (not r['verified'] or not r['limited'] or r['trace'])
 print(C.Counter((r['kind'],r['first']==r['second']=='Y' and not(r['conflict']or r['limited']) and r['verified']) for r in v))
if len(sys.argv)>2:
 assert sys.argv[2]==info['sha'];assert not dest.exists();assert dest.parent.stat().st_dev==f.stat().st_dev
 assert hashlib.sha256(f.read_bytes()).hexdigest()==info['sha'];f.rename(dest);print('delivered',dest)
