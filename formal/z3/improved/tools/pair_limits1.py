"""Metadata stress, not text validation.
A candidate join must match the frozen ordered pair even when its entire
numeric program, not merely its hit, is indistinguishable. No text I/O.
"""
from pathlib import Path
import json,hashlib,sys,collections as C,gzip
import pyarrow as pa,pyarrow.parquet as pq
assert __debug__ and sys.argv[1:] in [['stage'],['check']]
pa.set_cpu_count(1);pa.set_io_thread_count(1)
def pack(o):return (json.dumps(o,separators=(',',':'),sort_keys=True)+'\n').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def save(name,b):
 p=Path(name)
 if sys.argv[1]=='stage':
  with p.open('xb') as f:f.write(b)
 else:assert p.read_bytes()==b
ids=Path('ids').read_text().splitlines();assert ids==sorted(set(ids))
src=json.load(gzip.open('sources.json.gz')); raw=Path('../../../register/audit.parquet').read_bytes()
assert sha(raw)==src['pins']['register/audit.parquet']
reg=pq.read_table(pa.BufferReader(raw),filters=[('id','in',ids)],columns=['id','evidence'],use_threads=False).to_pylist()
Q={r['id']:json.loads(r['evidence'])['record']['question'] for r in reg}
assert len(reg)==len(Q)==len(ids);left=C.defaultdict(set);right=C.defaultdict(list);meta={};seen=set()
for i,r,p in zip(ids,src['rows'],map(json.loads,open('plain.jsonl')),strict=True):
 q=Q[i];a=q['doc'];b=q['second'];l,h,x,xx,y,yy=p['args']
 assert i==r['id']==p['id'] and q['unit']==r['unit'] and q['rules']==r['rules']==dict(a=[[x,x]],b=[[y,y]],mode='either')
 assert [l,h]==q['domain']==r['domain'] and x==xx and y==yy and l<=x<=h and l<=y<=h
 assert a['act_id']==b['act_id'] and a['cc']==b['cc']=='za' and a['lang']=='en'!=b['lang'] and a['sha']!=b['sha']
 assert b['sha'] not in seen;seen.add(b['sha']);left[a['sha']].add(x)
 # Not a matching criterion: intentionally remove provision identity while retaining these fields.
 k=(b['act_id'],b['lang'],q['edition'],q['unit'],l,h,y);right[k].append(i)
 meta[i]=dict(id=i,language=b['lang'],left=sha(pack(a)),right=sha(pack(b)),axis=[l,h],marks=[x,y],unit=q['unit'],plain_key=p['key'])
assert len({(Q[i]['doc']['sha'],meta[i]['language']) for i in ids})==len(ids)
def test(i,j):
 a,b=meta[i],meta[j];x,y=a['marks'];s,t=b['marks'];l,h=a['axis']
 assert a['axis']==b['axis'] and a['language']==b['language'] and a['unit']==b['unit']
 # Reconstruct both singleton programs, replacing the whole second record AND mark.
 assert a['plain_key']==sha(pack([l,h,x,x,t,t])) and y==t
 assert Q[i]['second']['file']==Q[j]['second']['file'] if i==j else Q[i]['second']['file']!=Q[j]['second']['file']
 # Frozen-join test, not independent verification of the join itself.
 assert (a['right']==b['right'])==(i==j)
 if i!=j:assert a['left']!=b['left']
counts=C.Counter();pred={};hist=C.Counter();examples=[]
for peers in right.values():
 hist[len(peers)]+=1
 for i,j in zip(peers,peers[1:]+peers[:1]):
  test(i,i);counts['accepted_original']+=1
  pred[i]=None if i==j else j
  if i==j:continue
  test(i,j);counts['detected_by_frozen_join_only_vs_plain_key']+=1
  if meta[i]['plain_key']==meta[j]['plain_key']:counts['also_same_original_key']+=1
  if meta[i]['marks'][0]!=meta[i]['marks'][1]:counts['on_hits']+=1
assert sorted([pred[i] or i for i in ids])==ids
# Independent pairwise check: exactly those rows with a compatible donor.
for i in ids:
 def eligible(j):
  if i==j:return False
  a,b=Q[i],Q[j]
  return all(a[t]==b[t] for t in ('edition','unit','domain')) and a['second']['lang']==b['second']['lang'] and a['rules']['b']==b['rules']['b']
 donors=[j for j in ids if eligible(j)]
 assert (pred[i] in donors if donors else pred[i] is None)
 examples.append(dict(**meta[i],compatible_others=len(donors),rotate_from=pred[i]))
counts.update(identifiers=len(ids),first_hashes=len(left),second_hashes=len(seen),multi_mark_first_hashes=sum(len(y)>1 for y in left.values()))
out=dict(counts=counts,group_sizes=hist,languages=C.Counter(m['language'] for m in meta.values()))
save('joins.jsonl',b''.join(map(pack,examples)));save('join_counts.json',pack(out));print('Join stress:',out)
