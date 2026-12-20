'''Additive inventory only. Run in work. Does not rewrite a grade, receipt or name in r1.'''
from strike import *
import pyarrow as pa,pyarrow.parquet as pq
from itertools import chain
J=lambda v:json.dumps(v,ensure_ascii=False,sort_keys=True)
assert len(A)==693 and len(S)==685 and len(dup)==386 and len(first)==203
assert h(R/'h17.json')=='f6263be201ef536d242b1e9272b8ea942e14bcc39b04a167abc7cafe94b0f11f'
assert h(R/'audit.parquet')=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541'
words=json.load(open(R/'h17.json'));assert set(words)==set(map(str,range(1,137)))
ref={v['id']:v for v in pq.read_table(R/'audit.parquet',use_threads=False).to_pylist() if v['kind']=='Lean'}
old={v['id']:v for v in json.load(open(R/'lean.json'))};assert set(ref)==set(old)
D=collections.defaultdict(list);CP=collections.Counter
for p in sorted(R.glob('strike*.json')):
 d=json.load(open(p));assert not d['outside'] and h(P(d['file']))==d['hash']
 for a in d['obs']:
  i=a['id'];assert i not in dup and i in entries
  if a['outcome']=='held':
   if a['item']in ['absent','And.right','closed']:a['note']='Theorem or projection, not domain data. No L007 from this.'
   elif entries[i]['ref']==117:a['note']='Any index gives an impossible day. This does not test ordinal.'
   else:
    assert entries[i]['ref']in [31,32];a['note']='Early exit; full body of this fixture field unnecessary.'
  a['packet']=p.name;D[i].append(a)
assert sum(len(v)for v in D.values())==587
sv={v['statement']:k for k,v in old.items()}
classes=dict(arrows='Changing a target or narrowing the choices in a graph.',ladder='Synthetic ordered rows; test boundary certificates.',orders='After the rules have been read, decide which can still act.',roots='Termination and uniqueness in a system of binary equations.',sharing='Compare two age rules on the same stipulated case.',stages='Which timed moves count with the cut points given?',lawspec='Check a typed flag or its dispatch at the printed interface.',substance='Relate a program to day steps, signed links or a nested exception tree.')
# Elaborated twice under two filenames only for some copies. Require evidence on the actual source or exact file hash.
assert h(P('formal-bulk/literal/Replay.lean'))==h(P('formal-bulk/extra/Replay.lean'))
assert P('formal/sharing/Cells.lean').read_text().startswith(P('formal/sharing/Bridge.lean').read_text().split('#print axioms')[0])
legacy=[];out=[]
for x in A:
 i=x['id'];op=x['path'].split('/')[1];s=x['statement'];sig=(s,x['proof']);n=x['name'];o=x.get('orig');r=x.get('ref',0);same=sv.get(s);flags=[];correct='Hold pending a reviewed card with real applications, failed twin, source lineage and inner premise tests.'
 info=S[i]if i in S else S[i.replace('extra/','literal/')];ds=D.get(dup.get(i,i),[])
 d=dict(path=x['path'],line=x['line'],sha=x['sha'],compiled=info,repeat=dup.get(i),pattern=r,prior=same,attempts=ds,rule='On first identical normalized statement and proof only. A broken script does not establish necessity.')
 if o:
  assert sig==(old[o]['statement'],old[o]['proof']);u=ref[o];reader=u['reader'];d['original']=o
  actual='Restatement in another file. '+u['actual'];claim=u['claim'];family=u['family'];grade='copy';flags=['L009'];correct='Refer to original '+o+'. Do not count twice.'
 else:
  reader=words[str(r)];claim=classes[op];family='general';grade='pending';actual='On these definitions only. '+reader
  if i in dup or same:
   flags.append('L009');grade='repeat';correct='Index as another occurrence, not another result. '+correct
  if n.startswith('q_') or r==70:
   family='test';flags+=['L008'];grade='test'
   if r==70:
    d['literal']=s;claim='Synthetic integer cell comparison.';actual='For the two stated records only, pick returns '+s.rsplit(' = ',1)[-1]+'. The reader saw only the shape.'
   elif 'Control' in i:claim='Replay of a development calendar, chain or guard control using prewritten fields.'
   else:claim='Replay on a subset of locked examples with inputs already chosen.'
   if r!=70:actual='Checks this tuple, not the translation. '+reader
   correct='Keep as regression data. Count applications separately from proof results.'
  elif r in (21,30,31,32,33,67,68,69):
   family='test';grade='test';claim='Small counterexample or interface fixture.';flags+=['L008'];correct='Keep only as a regression or example; does not verify input selection.'
  elif r in (23,24,25,34):
   flags+=['L002'];grade='interface';correct='Forwarding or expanding a definition; retain the adapter, not separate proof credit.'
  if r in (31,32,117):flags+=['L007'];actual+=' Insensitive to '+', '.join(a['item']for a in ds if a['outcome']=='held')+' here; do not use as a test of that component.'
  d.update(simple=bool(re.fullmatch(r'(?:rfl|by\s+(?:trivial|decide|simp[^;]*))',x['proof'].strip())),premise_coverage='binder references, not counterexamples',proof=x['proof'])
 out.append(dict(id=i,kind='Lean',family=family,statement=s,reader=reader,claim=claim,actual=actual,grade=grade,codes=' '.join(flags),repair=correct,evidence=J(d),composition=''))
print('family',CP(v['family']for v in out),'grade',CP(v['grade']for v in out),'flags',CP(chain.from_iterable(v['codes'].split()for v in out)))
print('probes',CP((a['test'],a['outcome'])for a in chain.from_iterable(D.values())), 'premises',CP(b for i in entries for p,b in S[i]['premises']))
assert all(v['reader']and v['actual']for v in out)and len({v['id']for v in out}-set(old))==693
p=R/'roll50.parquet';t=pa.Table.from_pylist(out);pq.write_table(t,str(p)+'.new');assert t.equals(pq.read_table(str(p)+'.new',use_threads=False));P(str(p)+'.new').replace(p);print(h(p))
