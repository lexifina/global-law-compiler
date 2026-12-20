"""Run in scratch after generate.py, with the actual logs put in that scratch."""
from pathlib import Path as P
import sys,re,json,hashlib,collections,subprocess
if not __debug__: raise RuntimeError('assertions required')
root=P(__file__).resolve().parent
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'),sort_keys=True)
manifest=root.parent/'basis-v1'/'manifest.jsonl'
assert hashlib.sha256(manifest.read_bytes()).hexdigest()=='dba71c1eff3ea63439050ed9eb1cfb902f74bbd3b6802f7fc6cd65ead5e6507a'
subprocess.run(['sha256sum','--quiet','-c',str(root/'input.sha')],check=True)
a=list(map(json.loads,open('index.jsonl')));ms=list(map(json.loads,open(manifest)))
assert len(a)==len(ms)==177 and [r['original_id'] for r in a]==(root/'queue.input').read_text().splitlines()
assert P('negative.exit').read_text()=='1\n'
blocks=P('negative.log').read_text().split('Reversed.lean:')
assert blocks.pop(0)=="'checked' depends on axioms: [propext]\n" and len(blocks)==354
fail={}
for block in blocks:
 m=re.fullmatch(r'(\d+):17: error: Tactic `decide` proved that the proposition\n((?: +[^\n]+\n)+)is false\n',block);assert m,block
 n=int(m[1]); assert n not in fail
 prop=' '.join(m[2].split());assert prop.endswith((' = true',' = false')),prop
 fail[n]=prop.endswith(' = true')
assert set(fail)==set(range(12,719,2))
values=P('read.log').read_text().splitlines();assert len(values)==69 and set(values)=={'true','false'}
assert {r['erase_index'] for r in a}==set(range(69))
status=[];by=collections.defaultdict(collections.Counter)
for i,(r,m) in enumerate(zip(a,ms)):
 assert hashlib.sha256(J(m).encode()).hexdigest()==r['prior_row'] and r['original_id']==m['original_id'] and r['new_id']==m['new_id']
 b=r['affirm']; z=values[r['erase_index']]=='true'
 assert r['reverse_line']==12+i*4 and fail[r['reverse_line']] is not b
 assert r['swap_line']==14+i*4 and fail[r['swap_line']] is b
 assert z==r['expected_erased']==m['attacks']['erased'] and b==m['attacks']['live']
 assert not m['admission_requested'] and m['disposition']=='retired'
 x=dict(ids=1,reverse_rejected=1,swap_rejected=1,named=int(bool(r['named_twin'])),erased_checked=1,term_different=int(r['erase_input_changed']),sign_changed=int(z!=b),prior_retired=1)
 by[r['family']].update(x);by['TOTAL'].update(x)
 status.append(J(dict(r,status='complete',erased_observed=z,swap_rejected=True,reverse_rejected=True,disposition='retired',admission_requested=False)))
assert len(by)==31 and by['TOTAL']['sign_changed']==64 and by['TOTAL']['named']==102
header='family ids reverse_rejected swap_rejected named erased_checked term_different sign_changed prior_retired'.split()
output=['\t'.join(header)]+['\t'.join([f]+[str(by[f][k]) for k in header[1:]]) for f in sorted(by)]
for name,data in [('families.tsv',output),('status.jsonl',status)]:
 s='\n'.join(data)+'\n'
 if '--stage' in sys.argv:
  with open(name,'x') as f:f.write(s)
 else:assert (root/name).read_text()==s
print('PASS',output[0],output[1],sep='\n')
