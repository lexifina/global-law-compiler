import time,os,json
from pathlib import Path
NAMES={n:'ledger/'+n+'.parquet' for n in ('all','identity','decisions','findings','links','sets','external','fresh')};NAMES.update(raw='ledger/raw.json',full='ledger/full.json')
def signature(p):
 f=os.stat(p);return [f.st_ino,f.st_mtime_ns,f.st_size]
def checked(expect=None,count=None):
 z={n:signature(p) for n,p in NAMES.items()};m=z['all'][1];v=json.load(open('../waves/coverage/total.json'));f=json.load(open(NAMES['full']))['ledger']['status']
 assert all(row[2]>0 for row in z.values())
 newer=[n for n,s in z.items() if n!='full' and s[1]>m];assert not newer and z['full'][1]>=m,('mixed ledger',newer)
 assert time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime(m//10**9))==v['ledger'],'page lag'
 assert count is None or f['copy']+f['official']==count, 'law count drift'
 assert (expect is None or z==expect) and z=={n:signature(p) for n,p in NAMES.items()},'release changed'
 return z
