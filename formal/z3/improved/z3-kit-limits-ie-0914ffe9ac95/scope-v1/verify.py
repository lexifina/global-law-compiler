# proofimp-z3-20261217-0555 | retirement coverage only
from pathlib import Path
import csv, gzip, hashlib, io, json, re, sys
from collections import Counter
root=Path(__file__).resolve().parent.parent
assert __debug__
def digest(b): return hashlib.sha256(b).hexdigest()
def read(n):
    p=root/n
    return gzip.decompress(p.read_bytes()) if n.endswith('.gz') else p.read_bytes()
def rows(n): return list(csv.DictReader(io.StringIO(read(n).decode()),delimiter='\t'))
def index(data,field='id',expected=None):
    result={d[field]:d for d in data}
    assert len(result)==len(data) and set(result)==(set(ids) if expected is None else expected),field
    return result
ids=read('ids').decode().splitlines()
assert len(set(ids))==len(ids)==258
assert digest(('\n'.join(ids)+'\n').encode())=='0914ffe9ac9591fda58c5dbeec88c21635fa82514f7b862d27abb3c4c6c7ab80'
items=rows('items.tsv'); assert [d['id'] for d in items]==ids
sc=index(rows('scope.tsv'))
man=index([json.loads(x) for x in read('manifest.jsonl').splitlines()],'original_id')
src=index(json.loads(read('sources.json.gz'))['rows'])
refs=index(json.loads(read('refs.json.gz'))); flow=index(json.loads(read('flow.json.gz')))
probes=index([json.loads(x) for x in read('probes.json.gz').splitlines()])
necessity=json.loads(read('necessity.json.gz'))
assert len(necessity)==184 and set(necessity)=={m['plain_key'] for m in man.values()}
dates=index(json.loads(read('date_trials.json'))['calendar'],expected={x['id'] for x in items if x['unit']!='printed integer'})
assert len(dates)==7
def load(n,field):
    lines=read(n+'.jsonl').splitlines(True)
    data=[json.loads(x) for x in lines]
    if field:
        for d,b in zip(data,lines): assert man[d['id']][field]==digest(b),d['id']
    return index(data)
plain=load('plain','plain_sha'); review=load('reviews','review_sha'); scores=load('official',None)
expected_angles=dict(faithfulness='block',generality='block',reuse='block',robustness='changes needed',scope='block')
def classification(s,unit):
    if unit=='printed integer': return re.match('Candidate integer transcription for (.*?) at character',s['scope'])[1]
    if unit=='day': return re.match('If same (.*?) instrument',s['scope'])[1]+' '+re.search(r'\d{4}-\d\d',s['scope'])[0]
    assert unit=='day of month'
    return s['scope'].split(',')[0]
def table(a,b): return [[],[]] if a==b else [[[a,a]],[[b,b]]]
def check(row):
    i=row['id']; m,s,p,v,o=man[i],src[i],plain[i],review[i],scores[i]
    assert m['group']==root.name and m['record_hash']==s['record_hash']
    for k in ['cc','second_cc','unit']: assert row[k]==m[k]==sc[i][k]
    for k,side in [('',s['doc']),('second_',s['second'])]:
        for key,col in [('act_id','act'),('prov_id','provision'),('cc','cc')]: assert side[key]==row[k+col],(i,key)
    assert m['new_id'] is None and m['status']==sc[i]['status']==row['disposition']=='retired'
    assert v['angles']==expected_angles and set(v['defects'])=={f'L{x:03}' for x in range(1,20)}
    assert p['key']==v['evidence']==m['plain_key']
    assert (o['kind'],o['family'],o['version'])==('z3','kit:limits','v3')
    assert o['q']==m['before_q']==m['after_q']==0
    assert not any([o['excellent'],m['excellent_before'],m['excellent_after']])
    assert o['points']==m['points'] and o['original']==m['original_codes'] and o['remaining']==m['remaining']
    for k in ['verified','failed']: assert o[k]==m['gates'][k]
    assert o['verified']==['L012'] and {'L014','L017'}<=set(o['original'])
    a,b=int(row['a']),int(row['b']); lo,hi=s['domain']
    assert lo<=a<=hi and lo<=b<=hi and s['rules']==dict(a=[[a,a]],b=[[b,b]],mode='either')
    assert p['args']==[lo,hi,a,a,b,b] and p['result']==table(a,b) and p['hit']==(a!=b)
    assert p['twin_flip'] and p['plain'] and p['erased_at_l'] and s['attack']['box']=='sat'
    assert set(necessity[p['key']]['tests'])==set(map(str,range(16)))
    t=p['synthetic']; assert t['observed'][0]==[[],[]]
    for j,key in enumerate(['clean','planted','hidden']):
        l,r,u,w=t[key]; assert l==r and u==w and (l==u)==(j==0) and t['observed'][j]==table(l,u)
    z=probes[i]; assert int(sc[i]['global+worked'])==z['pairs'] and z['replay'] and z['explanation']
    assert {'lower','upper'}==set(z['guards'])
    assert flow[i]['status']==row['flow']
    if row['flow']=='no locator':
        assert s['doc']['part']=='packet' and refs[i]['blocked']=='packet, no certified locator'
        label='packet'
    else:
        for language in ['english','irish']: assert refs[i][language] and flow[i][language]['mutants']
        label={'international/treaty-on-the-functioning-of-the-european-union':'TFEU','international/euratom-treaty':'Euratom'}[row['act']]
    if i in dates:
        date=dates[i]; assert date['all_fit'] and date['days']!=date['synthetic_days'] and date['days']==hi
    return dict(**row,source_group=label,role=classification(s,row['unit']),family=o['family'],codes=','.join(o['original']),
        queue_match='complete',source_review='complete',defects_and_angles='complete',attacks='complete',
        plain_replay='complete',gate_review='complete',date_trial='complete' if i in dates else 'n/a',
        decision='complete',manifest_check='complete',q_before=m['before_q'],q_after=m['after_q'],
        legal_admission='none',status='complete')
result=[check(r) for r in items]
buf=io.StringIO(); out=csv.DictWriter(buf,fieldnames=list(result[0]),delimiter='\t',lineterminator='\n')
out.writeheader(); out.writerows(result); data=buf.getvalue().encode()
if sys.argv[1:]==['emit']: sys.stdout.buffer.write(data)
else:
    assert sys.argv[1:]==['check'] and data==(root/'scope-v1/STATUS.tsv').read_bytes()
    groups=Counter((r['second_cc'],r['source_group'],r['role'],r['a']!=r['b']) for r in result)
    for k,n in sorted(groups.items()): print(*k,n)
    print('OK: 258 unique IDs, complete disposition evidence, no legal admissions;',digest(data))
