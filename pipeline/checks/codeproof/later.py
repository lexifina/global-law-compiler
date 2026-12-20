"""Later ledger and legacy audit overlap. No new readings or raw outputs."""
from counted import sample
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime,timezone
import csv,json,duckdb,re

def now():return datetime.now(timezone.utc).isoformat(timespec='seconds')
def check():
    a=sample(); start=now();c=duckdb.connect(config={'threads':1,'memory_limit':'400MB'})
    fs=[Path('../../detect/ledger')/(s+'.parquet') for s in ('all','identity','decisions','findings')]
    def state():return [(f.stat().st_ino,f.stat().st_size,f.stat().st_mtime_ns) for f in fs]
    pre=state()
    ids=c.execute('''select d.batch,d.tag,d."group",i.key,d.cc,d.verified,d.excluded
      from '../../detect/ledger/decisions.parquet' d join '../../detect/ledger/identity.parquet' i using(source)
      where d.tag in (select unnest(?)) and d.batch in ('r01','r02','r03')''',[[x['tag'] for x in a]]).fetchall()
    pool={(x['r'],x['tag'],x['group'],x['cc']):x for x in a}
    by={key:pool[r,t,g,cc] for r,t,g,key,cc,v,e in ids if v and not e};assert len(ids)==len(by)==len(pool)==948
    later=c.execute('''select key,status from '../../detect/ledger/all.parquet' where scope='law' and key in (select unnest(?))''',[list(by)]).fetchall()
    assert len(later)==len(dict(later))==len(by)
    src=c.execute('''select key,origin,cc,status from '../../detect/ledger/findings.parquet' where scope='law' and key in (select unnest(?))''',[list(by)]).fetchall()
    c.close();assert pre==state();kept={k for k,v in by.items() if v['kept']};now_kept={k for k,s in later if s in ('copy','official')}
    match=defaultdict(list);counted=set();hit=Counter();uniq=set()
    for k,i,cc,s in src:
        assert cc==by[k]['cc']
        if i:match[i,cc].append(k)
    audits=[f for f in Path('../../qa').glob('audit[0-9]*/audit.tsv') if re.fullmatch(r'audit\d+',f.parent.name)]
    usable={j:z[0] for j,z in match.items() if len(z)==1}
    if usable:
        for f in audits:
            with f.open() as inp:
                for x in csv.DictReader(inp,delimiter='\t'):
                    k=usable.get((x.get('id'),(x.get('cc') or '').lower()))
                    if not k:continue
                    uniq.add(k)
                    if k in kept:counted.add(k)
                    hit['real' if x.get('verdict')=='real' else 'other']+=1
    print(json.dumps(dict(start=start,end=now(),joined=len(ids),kept=len(now_kept),added=len(now_kept-kept),
        lost=len(kept-now_kept),findings=len(src),unique_origin_cc=len(usable),audits_available=len(audits),
        audits_read=len(audits) if usable else 0,linked=len(uniq),counted_link=len(counted),reports=hit),indent=1))
if __name__=='__main__':check()
