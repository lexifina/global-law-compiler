"""Diagnostic only. Check every atom vs the held file.
Predict position sensitivity, then change one source token in memory, keeping its neighbors.
"""
from pathlib import Path as P
import json,gzip,sys,collections,itertools,re
from digitflow1 import flow,H,signature,mutate
assert __debug__ and sys.argv[1:] in (['check'],['stage'])
counts=collections.Counter();results=[]
root=P('/data/lint/corpora/ireland-law/international').resolve()
def load(d,lang):
 path=P('/data/lint',d['file']).resolve();assert root in path.parents
 raw=path.read_bytes();assert H(raw)==d['sha'];atoms=flow(raw,lang)
 for t in atoms:
  a,b=t['cue'];i,j=t['start'],t['end'];assert a<=i<j<=b
  assert H(raw[i:j])==t['sha'] and H(raw[a:b])==t['cue_sha']
 # Check the digit projection against all the original (source order) offsets.
 actual=sorted((t['start'],t['end'],t['value']) for t in atoms if raw[t['start']:t['end']].isdigit())
 assert actual==[(n['start'],n['end'],n['value']) for n in d['nums']]
 selected,=[k for k,t in enumerate(atoms) if t['start']==d['nums'][d['selected']]['start']]
 counts['word_slots']+=len(atoms)-len(actual)
 return raw,atoms,selected

def trial(d,raw,atoms,k,lang,other):
 orig=signature(atoms);assert orig==other
 assert signature(flow(b'\n'+raw,lang))==orig
 counts['prefix_stable']+=1;cases=[]
 for idx,t in enumerate(atoms):
  z,new=mutate(raw,t);assert new!=orig[idx]
  predicted=orig[:idx]+[new]+orig[idx+1:];observed=signature(flow(z,lang))
  assert observed==predicted and observed!=other
  # The original point checker reads just one digit by character offset.
  # Require its *actual slice* unchanged to count a hidden mutant.
  n=d['nums'][d['selected']];a=n['char'];b=a+n['end']-n['start']
  unchanged=z.decode()[a:b]==raw.decode()[a:b]
  if idx==k:assert not unchanged
  counts['one_edit']+=1;counts['hidden_at_char']+=unchanged
  cases.append([idx,H(z),new,unchanged])
 return dict(selected=k,stream=atoms,mutants=cases)

for r,s,p in zip(json.load(gzip.open('refs.json.gz')),json.load(gzip.open('sources.json.gz'))['rows'],map(json.loads,open('plain.jsonl')),strict=True):
 assert r['id']==s['id']==p['id'];record=dict(id=r['id']);results.append(record)
 if 'blocked' in r:
  record.update(status='no locator');counts['no_locator']+=1;continue
 a,b=r['english'],r['irish'];x,u,j=load(a,'en');y,v,k=load(b,'ga')
 aa,bb=signature(u),signature(v);assert aa==bb and (j!=k)==p['hit']
 assert [aa[j][0],bb[k][0]]==p['args'][2::2]
 record.update(english=trial(a,x,u,j,'en',bb),irish=trial(b,y,v,k,'ga',aa))
 record['status']='crossed' if j!=k else 'same slot';counts[record['status']]+=1
 counts['slots']+=len(aa);counts['unselected_slots']+=len(aa)-len({j,k})
 counts['raw_digit_difference']+=[n['value'] for n in a['nums']]!=[n['value'] for n in b['nums']]
 counts['reordered']+=sum(t['start']!=h for t,h in zip(u,sorted(t['start'] for t in u)))
# Independent synthetic diagrams: put words between earlier and later numbers;
# test list and single reversals with all ties; wrong units or wrong relation must not pass.
for a,b,c in itertools.product((1,4,77),repeat=3):
 en=f'{a} paragraphs {a} and {b} of Article {c}, paragraph {b} of Article {a}, 15 days {c}'
 ga=f'{a} Airteagal {c}({a}) agus ({b}), Airteagal {a}({b}), cúig lá dhéag {c}'
 def sig(x,l):return signature(flow(x.encode(),l))
 gold=[(v,'digit') for v in (a,c,a,b,a,b)]+[(15,'days'),(c,'digit')]
 assert sig(en,'en')==sig(ga,'ga')==gold
 assert sig(en.replace('days','years'),'en')!=gold
 assert sig(ga.replace('cúig','cuig'),'ga')!=gold
 assert sig(en.replace('paragraphs','units'),'en')!=gold or a==b==c
 counts['synthetic']+=1;counts['unobservable_rotation']+=a==b==c
print('Flow',dict(counts))
for name,obj in [('flow.json.gz',results),('flow_counts.json',counts)]:
 b=(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
 if name.endswith('.gz'):b=gzip.compress(b,mtime=0)
 if sys.argv[1]=='stage':
  with open(name,'xb') as f:f.write(b)
 else:assert P(name).read_bytes()==b
