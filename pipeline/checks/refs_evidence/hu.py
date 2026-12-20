"""Corroborate national HU indexed version against the held NJT time-state list and text."""
from pathlib import Path
import re,hashlib
import datetime as calendar
from functools import lru_cache
from verify import *

def parse(s,cut):
    ids=re.findall(r'https://njt\.jog\.gov\.hu/jogszabaly/([0-9]{4}-[0-9]+-[0-9A-Z]{2}-[0-9A-Z]{2})\b',s)
    if len(ids)!=1 or 'Nemzeti Jogszabálytár' not in s:return
    if '| Hatályos (In-force) |' in s and '| NJT időállapot |' in s:idx=3
    elif '| Időállapot | NJT |' in s:idx=2
    else:return
    rows=[]
    for l in s.splitlines():
        if not l.startswith('|') or l.startswith(('| Hatályos (In-force)','| Időállapot | NJT','| ---')):continue
        cells=[q.strip() for q in l.split('|')]
        if len(cells)!=5 or cells[-1] or not cells[idx].startswith(ids[0]+'.'):return
        try:
            n=int(cells[idx].split('.')[1]);dt=calendar.date.fromisoformat(cells[1]).isoformat()
        except ValueError:return
        if n<1 or dt!=cells[1] or dt>cut or cells[idx]!=ids[0]+'.'+str(n):return
        if rows and (dt<=rows[-1][0] or n<=rows[-1][1]):return
        rows.append((dt,n))
    if rows:return rows[-1][0],ids[0]+'.'+str(rows[-1][1])

def exercise():
    p='Forrás: Nemzeti Jogszabálytár, https://njt.jog.gov.hu/jogszabaly/2010-9-00-01\n| Időállapot | NJT | Módosította |\n| --- | --- | --- |\n'
    r='| 2011-05-01 | 2010-9-00-01.1 | A |\n';z='| 2012-09-01 | 2010-9-00-01.2 | B |\n'
    assert parse(p+r+z,'2020-01-01')==('2012-09-01','2010-9-00-01.2')
    for s in (p+z+r,p+r+r,p+r+z.replace('-01.2','-11.2'),p+r+z.replace('2012','2027'),p+r+z.replace('09-01','09-31')):assert not parse(s,'2020-01-01')
    print('6 NJT parser tests OK')

def build():
    d=T.db();u='hu';p='national';st=setup(p,u);b=st[0];root=T.folder(p,u)
    cut=iso(T.read(b/'corpus.json')['built']);assert cut=='2026-11-26'
    assert 'NJT\'s consolidated text' in (b/'README.en.md').read_text() and u not in effect.HOOK
    d.sql("""create temp table selected as select p.* exclude(cohort,qa),c.* exclude(key),e.cited,e.guard_result,e.a prior_a,e.b prior_b
        from 'pin.parquet' p left join 'coords.parquet' c using(key) join 'evidence.parquet' e using(key)
        where e.unit='hu' and e.part='national' and e.cited is not null and e.origin='pin' and e.lang='hu'""")
    acts=set(a for a, in d.sql('select distinct act from selected').fetchall());meta=metadata(d,p,u,st,acts)
    counts=Counter();data={};proofs=[];fresh=[]
    for act,path,yr,start,end in d.execute("select act_id,corpus_path,year,in_force_from,in_force_to from read_parquet(?) where act_id in (select distinct act from selected)",[str(root/'acts.parquet')]).fetchall():
        if not meta.get(act) or meta[act][2] or act!=path or end:continue
        if not act.startswith(('torvenyek/','rendeletek/')):continue
        readme=localfile(b,act+'/README.md')
        if not readme or readme.stat().st_size>1500000:continue
        raw=readme.read_bytes();s=raw.decode();a=parse(s,cut)
        if not a or restricted(s.split('https://')[0]):continue
        dt,njt=a
        if dt<'2010-01-01' or not yr or str(yr)!=njt[:4] or int(yr)>int(dt[:4]) or (iso(start) and iso(start)>dt):continue
        data[act]=(dt,njt,hashlib.sha256(raw).hexdigest())
    print('screened acts, metadata candidates',len(acts),len(data))
    q=d.execute('''select s.*,v.file,v.text,v.quality,v.path,v.label_raw,v.heading,v.context,v.line_start,v.line_end,v.in_force_from,v.in_force_to
           from selected s join read_parquet(?) v on s.act=v.act_id and s.prov=v.prov_id order by act,prov,key''',[str(root/'provisions.parquet')])
    seen=set()
    for x in T.rows(q):
        k=x['key'];act=x['act'];f=x['file'];t=x['text'];assert k not in seen;seen.add(k)
        if act not in data:counts['metadata']+=1;continue
        dt,njt,md=data[act]
        if not f.startswith(act+'/') or badfile(f) or not f.endswith('.md') or T.uid(t)==T.TEXT:counts['path']+=1;continue
        raw,sha=filebytes(b,f);block=t.encode()
        if not raw or not block or raw.count(block)!=1:counts['body']+=1;continue
        if (iso(x['in_force_from']) and iso(x['in_force_from'])>dt) or x['in_force_to']:counts['bounds']+=1;continue
        md2=(dt,'HU:NJT-state',None,meta[act][3]);r=scan(x,st,md2,f,x['quality'],t,*[x[g] for g in 'path label_raw heading context line_start line_end in_force_from in_force_to'.split()])
        assert r['target']==x['cited'] and (r['a'],r['b'],r['guard_result'])==(x['prior_a'],x['prior_b'],x['guard_result'])
        assert r['citing_context']!='operative' and not r.get('target_issue')
        counts['matched']+=1
        proofs.append([k,dt,njt,'https://njt.jog.gov.hu/jogszabaly/'+njt.split('.')[0],md,sha])
        fresh.append([k]+[r.get(z) for z in fields[1:]])
    print('checked',len(seen),counts);assert len(seen)==d.sql('select count(*) from selected').fetchall()[0][0]
    for name,header,rows in [('HU-DATES.tsv','key state_date njt url readme_sha256 file_sha256'.split(),proofs),('hu-core.tsv',fields,fresh)]:
        with open(name+'.new','w') as fp:
            w=csv.writer(fp,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(sorted(rows))
        if '--check' in sys.argv:
            assert digest(name+'.new')==digest(name),name
            P(name+'.new').unlink()
        else:os.replace(name+'.new',name)
if __name__=='__main__':exercise();build()
