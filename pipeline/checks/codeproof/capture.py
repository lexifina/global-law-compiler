"""Private aggregate supplement. Read-only ledger join on frozen screened panel.
No evidence, per-item IDs or vote strings stored. Order pinned in analysis.py.
"""
from analysis import data,digest
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,duckdb,sys,hashlib

def utc(s):return datetime.fromtimestamp(s,timezone.utc).isoformat(timespec='seconds')
def capture():
    A,_,_=data(); assert len(A)==948
    L=Path('../../detect/ledger'); K=Path('../../waves/coverage/total_keys.parquet')
    files=[L/(p+'.parquet') for p in ('all','decisions','identity')]+[K]
    def stat():return {p.name:(utc(p.stat().st_mtime),p.stat().st_size,p.stat().st_ino) for p in files}
    before=stat(); Now=lambda:datetime.now(timezone.utc).isoformat(timespec='seconds')
    start=Now(); c=duckdb.connect(config={'threads':1,'memory_limit':'600MB'})
    v=c.execute('''select a.status,a.ambiguous,a.scope,len(a.checked),d.tag,i.key,d.status,
        d.batch,d."group",d.k,d.verified,d.excluded,d.cc,d.lang,d.level
        from '../../detect/ledger/decisions.parquet' d join '../../detect/ledger/identity.parquet' i using(source)
        join '../../detect/ledger/all.parquet' a using(key)
        where d.tag in (select unnest(?)) and d.batch in ('r01','r02','r03')''',[[x['tag'] for x in A]]).fetchall()
    by={r[4]:r for r in v}
    assert len(v)==len(by)==len(set(r[5] for r in v))==948
    kept=c.execute('''select key from read_parquet(?) where key in (select unnest(?))''',[str(K),[r[5] for r in v]]).fetchall()
    kept={r[0] for r in kept};assert before==stat(); c.close()
    counts=Counter();membership=''; status=''; qa=Counter()
    lookup=json.load(sys.stdin) if '--overlap' in sys.argv else {}
    for x in A:
        a,b,scope,n,tag,key,d,r,g,k,verified,excluded,cc,lang,level=by[x['tag']]
        assert verified and not excluded and scope=='law'
        assert (r,g,k,cc,lang,level)==tuple(x[j] for j in ('r','group','k','cc','lang','level'))
        assert x['errors']==(d=='copy'); keep=a in ('copy','official')
        if keep:assert x['errors']
        counts[(a,b,n,x['errors'],key in kept)]+=1
        status+=('C' if keep else 'a' if b else 'l' if a=='lead' else 'x')
        membership+='Y' if key in kept else 'N'
        if digest(key) in lookup:qa[(keep,str(lookup[digest(key)]))]+=1
    print('ledger counts (status,ambiguous,checks,YY,total_keys)');print(counts);print('external overlap',qa)
    print('times',start,Now(),before)
    return dict(utc=start,files=before,panel_status=status,total_keys=membership)
if __name__=='__main__':
    s=capture()
    if '--save' in sys.argv:
        with open('snapshot.json','x') as f:json.dump(s,f,indent=2)
