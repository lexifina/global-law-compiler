"""read-only timing gate replay on the selected IDs.
From the group directory: /data/lint/venv/bin/python -B coverage-v1/timing.py
No evaluator flags, publication or edits to the earlier kit profile.
"""
from pathlib import Path as P
from collections import Counter
import hashlib,sys,subprocess,os,json
assert __debug__
base=P.cwd();std=(base/'../../../standard').resolve();H=lambda b:hashlib.sha256(b).hexdigest()
pins={
 'score.py':'b68b04a600a04ff3b7294a5b5f6819f01fb9b7f87fc107b73e9de75aa41188d8',
 'q.py':'269f2835f67b8c3e16dd03dcd2ada5ed3cbae15bb4309ee08c053d548848f608',
 'q2.py':'d02c4cc66b77069fe38bf409fdb780a566231cba2c4d0b33109acf9706177738',
 'q3.py':'f2027651c111d838eaff6415f98d117ec5e90a115d76603e7a829e3bdefd0ca9',
 'review.py':'af86a489b6c991326a0cae4de04bc5eb97ce00abe19fd7b38d4113b10f930d78',
 'lookup.py':'ac65c334047b311005c5aaac885335c2e414fda22e497ffffc126bd8ae45c635',
 '../STANDARD.md':'75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110',
 '../quality.parquet':'d21212ec8bc7ba5b617684a1b6e8804f7d7f741eed56f3b71610094b9d1df3e2'}
def check():
 for name,h in pins.items():assert H((std/name).read_bytes())==h,name
 assert H(P('manifest.jsonl').read_bytes())=='cdd65b89748c434d68fed31ad79d856c603118a40395969e89a528ddae43ecd9'
 assert H(P('ids').read_bytes())=='8df8385a49c95666b44f65df6fb06a0380415024a07b72c3a5797023f4e50dbf'
check()
ids=P('ids').read_text().splitlines();wanted=set(ids);assert len(ids)==len(wanted)==85
lookup=subprocess.check_output([sys.executable,'-B',std/'lookup.py'],input=P('ids').read_bytes());assert lookup==P('official.jsonl').read_bytes()
# The official legacy and route entry points require intact, pinned partitions.
# Use them unmodified, project immediately; no custom gates or merit inputs.
sys.path.insert(0,str(std));os.chdir(std)
import score
pool={x['id']:x for x in score.legacy()}
score.route(pool);selected={i:pool[i] for i in ids};del pool
os.chdir(base);check()
profiles=Counter();dos=Counter();observed=Counter();retired=[]
for i,q,m in zip(ids,map(json.loads,lookup.splitlines()),map(json.loads,open('manifest.jsonl')),strict=True):
 x=selected[i];assert q['receipt'] is None and 'receipt' not in x and q==dict(x,receipt=None)
 assert q['kind']=='z3' and q['version']=='v3' and q['strength']==q['diagnostic']=='timing'
 assert q['family']=='bench:'+m['task'] and q['id']==m['original_id']==i
 assert m['new_id'] is None and m['status']=='retired' and m['why'] and m['change']
 assert m['evidence']==q['evidence'] and m['points']==q['points'] and m['gates']=={k:q[k] for k in ['verified','failed']}
 assert m['original_codes']==q['original']==m['remaining']==q['remaining']==[]
 assert q['verified']==[] and set(q['failed'])==set('L001 L002 L005 L006 L012 L015 L016 audit fault search strength unique witness'.split())
 assert m['before_q']==m['after_q']==q['q']==0 and m['excellent_before'] is m['excellent_after'] is q['excellent'] is False
 profiles[m['task'],m['source'],m['n']]+=1;dos[m['source'],m['task']]+=1;observed[m['task'],m['measured']]+=1
 retired.append([i,m['source'],m['task'],m['method'],m['n'],m['measured'],q['q'],score.record(m)])
assert len(profiles)==55 and len(retired)==85
print(json.dumps(dict(ids=retired,by_source=sorted([s,t,n] for (s,t),n in dos.items()),profile_count=len(profiles),status='complete',lookup=H(lookup)),separators=(',',':')))
