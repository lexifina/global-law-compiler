"""Within-batch cache partitions, not scope equivalences.
Run from the LU via PL via CZ group via KE (adapted via IT and GN from DE). Reconstruct the two digests without importing producer code.
Schema.seal binds the timestamp only to the outer receipt. No current-engine claim.
"""
import json,hashlib,itertools,collections,sys,datetime
from pathlib import Path
import pyarrow as pa, pyarrow.parquet as pq
assert __debug__
pa.set_cpu_count(1);pa.set_io_thread_count(1)
H=lambda b:hashlib.sha256(b).hexdigest()
assert H(Path('../../../../kit/formal/schema.py').read_bytes())=='8c88825e5b6d1c9945af6f7179ab320f228638891ec98f390df1744b56358eb5'
def canonical(o):return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def unique(pairs):
    d=dict(pairs);assert len(d)==len(pairs);return d

def numeric(q):
    a,b=q['rules']['rows'];return H(canonical(q['domain']+a+b)+b'\n')

def inner(r):return {k:r[k] for k in ('version','kind','engine','question')}
def seal(r):
    b=inner(r);return H(canonical(b)),H(canonical([r['locked_at'],b]))

def inspect(i,r):
    assert set(r)==set(inner(r))|{'locked_at','id','receipt'} and r['kind']=='z3'
    a,b=seal(r);assert a==r['id'] and b==r['receipt'] and 'kit:'+b==i
    stamp=datetime.datetime.fromisoformat(r['locked_at'])
    changed=(stamp+datetime.timedelta(seconds=1)).isoformat()
    c,d=seal(dict(r,locked_at=changed));assert a==c and b!=d
    q=r['question'];assert q['template']=='impossible' and q['doc']['cc']=='lu'
    alt=dict(q,scope=q['scope']+'!')
    assert len(canonical(alt))==len(canonical(q))+1 and numeric(alt)==numeric(q)
    e,f=seal(dict(r,question=alt));assert a!=e and b!=f
    return a,H(canonical(q)),numeric(q)

ids=json.load(open('batch.json'))['ids']
rows=pq.read_table('../../../register/audit.parquet',columns=['id','evidence'],filters=[('id','in',ids)],use_threads=False).to_pylist()
assert len(rows)==len(set(ids))==len(ids)==50
rec={v['id']:json.loads(v['evidence'],object_pairs_hook=unique)['record'] for v in rows}
plain={p['id']:p for p in map(json.loads,open('plain.jsonl'))}
keys={i:inspect(i,rec[i]) for i in ids}
counts=collections.Counter();by_number=collections.defaultdict(list);by_body=collections.defaultdict(list)
for i,(body,question,num) in keys.items():
    assert num==plain[i]['program_key'];by_body[body].append(i);by_number[num].append(i)
for i,j in itertools.combinations(ids,2):
    a,b=rec[i],rec[j];same=keys[i][0]==keys[j][0];same_num=keys[i][2]==keys[j][2]
    assert same==(canonical(inner(a))==canonical(inner(b)))==(keys[i][1]==keys[j][1])==(canonical(a['question'])==canonical(b['question']))
    if same:assert same_num and a['locked_at']!=b['locked_at']
    counts['restamped' if same else 'numeric_only' if same_num else 'different']+=1
for i,(body,question,num) in keys.items():
    same=sorted(by_body[body]);other=sorted(set(by_number[num])-set(same))
    emit=dict(original_id=i,record_id=body,question_sha=question,program_key=num,
        body_representative=same[0],body_count=len(same),numeric_only_peer=next(iter(other),None),
        numeric_only_receipts=len(other),distinct_other_bodies=len({keys[p][0] for p in other}),
        timestamp_only='inner same; receipt changed',scope_byte='program same; both digests changed')
    print(canonical(emit).decode())
print('receipt classes:',len(by_body),'bodies by multiplicity',dict(collections.Counter(map(len,by_body.values()))),
      len(by_number),'programs;',dict(counts),'unordered pairs;',sum(len({keys[p][0] for p in v})>1 for v in by_number.values()),'mixed programs',file=sys.stderr)
