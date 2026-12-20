from pathlib import Path as P
import json,re,gzip,collections,sys,time,hashlib
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
b=P('proofs/register');arch=P('proofs/archive')
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
def load(f):return json.load(open(f))
def rows(f):return map(json.loads,(gzip.open if str(f).endswith('.gz') else open)(f))
def tsv(f):return dict(l.rstrip().split('\t',1)for l in open(b/f)if '\t'in l)
R=[];families=collections.defaultdict(list);names={};blind=tsv('blind.tsv');zblind=tsv('zblind.tsv')if (b/'zblind.tsv').exists()else{}
from enrich import compose
zblind.update(tsv('more.tsv'))
claims=load(b/'descriptions.json')['claims']
A={x['id']:x for f in ['second','relay']for x in rows(b/(f+'.jsonl'))}; L=load(b/'lean.json')
for i,axs in load(b/'axioms.json').items():A[i]['axioms']=axs
def put(k,i,f,st,plain,claim,actual,grade,codes,repair,evidence):
 R.append(dict(kind=k,id=i,family=f,statement=st,reader=plain,claim=claim,actual=actual,grade=grade,codes=' '.join(sorted(set(codes))),repair=repair,evidence=J(evidence)))
 if k=='Z3':families[f].append(R[-1])
used=collections.Counter(d.rsplit('.',1)[-1]for x in A.values()for d in x.get('deps',[]))
empty={'same_spec':'Boolean spelling of inequality, no comparison to a second source.', 'return_exception':'Truth constants, no variable rule or exception.','anchor':'Every function has one output, even a constant. Does not validate a link.','calendarTrue':'True; deliberate negative compilation fixture.'}
notes={'weekday_spec':'Euclidean remainder, even for the wrong ordinal; not day numbering.', 'join_exact':'Restatement with equality on events, no check of activation.','robust_lead':'Uses existence AND universality; no reading is constructed.', 'finite_readings':'Needs both completeness of the list and correct votes.','overOthers':'Natural subtraction saturates; the bound on votes is redundant.','checked':'Transports the sign via an assumed equivalence, checked separately in applications.', 'compare_spec':'Unequal inputs have no common copy. Not a text comparison.', 'product_spec':'Reuses accrues_pow; not an independent calculation.', 'sum_spec':'Reuses tally_spec; not a second sum.', 'omitted_spec':'Membership bridge, not completeness of a list.'}
drops=load(b/'strictdrop.json');ground=load(b/'ground.json');gs=load(b/'groundsum.json')
assert gs['rc']==0 and gs['sha']==hashlib.sha256((b/'Ground.lean').read_bytes()).hexdigest() and set(drops)==set(ground)
why={
'joint_spec':'Maps a failed self-intersection to empty bounds, reusing touch_spec.',
'resolveAll':'Connects the implemented all-test with indexed paths. Does not establish correct segmentation or labels.',
'absent_spec':'Useful bridge from a negative membership flag to absence of a matching stored endpoint.',
'omitted_spec':'Extracts an existential missing-list item from a flag. No check of completeness.',
'sum_spec':'Links the flag to the sum via tally_spec, not a second calculation.',
'product_spec':'Links the flag to repeated multiplication via accrues_pow, not an independent formula.',
'both_spec':'Two positions tested against one; retain only as a Boolean interface regression.',
'compare_spec':'Recasts comparison as existence of a shared copy. Interface only, no matching or transcription check.',
'reach_spec':'Turns an executable negative search into no walk using conn_spec, on supplied links only.',
'cycle_spec':'Lifts the graph search to an existential returning edge using conn_spec. Does not establish dependence.'}
for x in L:
 i=x['id'];st=x['statement'];n=x['name'];key='calendarTrue' if st==': True'else x['key'];a=A.get(i,{});q=n.startswith('q_');fixture='/Test'in i
 single=not fixture and n in 'brHole brFails brRepair passES passRO passNL passFI passFR largeES jumps'.split()
 f='tests'if q or fixture else 'single_law' if single else 'general';c=[];grade='conditional';dup=names.setdefault(st,i);simple=bool(re.fullmatch(r'(?:by\s+)?(?:rfl|trivial|simp(?: only)?(?: \[.*?\])?|decide|True.intro)',x['proof'],re.S))
 plain=blind.get(key,'PENDING');claim=claims.get(n,plain);real=notes.get(key,plain);fix='Require a live instance and a negative instance; retain only for the stated abstraction.'
 if i in drops:a['explicit']=drops[i];a['grounding']=ground[i]
 if not used[n]and f=='general':c+=['L010']
 if simple:fix+=' Short bridge: normalization only; give no separate discovery credit.'
 if key in ('join_exact','weekday_spec','anchor'):c+=['L007']
 if key=='overOthers':c+=['L016']
 if q:
  plain=('Affirms'if st.endswith('true')else 'Denies')+' this condition on the displayed constants: '+plain;claim='Certify the routed answer on a frozen row.';real='Sign '+st.split()[-1]+' checked by computation on supplied arguments; does not test conversion from text.';grade='test';c+=['L008','L014'];fix='Keep as a sign regression, require fresh transcription from bytes for evidence.'
 if single:claim='Apply the rule to one transcribed table.';real=plain+' Conditional on those constants.';grade='hold';c+=['L008'];fix='Fresh reading of held text; scope and input capture remain outside proof. See tables2.json, Seams.lean.'
 if single:
  a['bytes_test']=e=load(b/'seams.json')[n]
  real+=' Separate reading of selected fields: '+str(e['flips'])+' of 20 controlled changes flip this test; the other '+str(e['stable'])+' do not. '+e['source']['scope']
  if n=='brRepair':real+=' Tested relative correction: fix the lower limit of II and decrement the first resident of VI.'
 if fixture:grade='test';claim='Development fixture only.'
 if simple and key not in empty:real=why[n]
 if key in empty:grade='archive';c+=['L002'];real=empty[key];fix='Exclude from evidence; keep only as a test.'
 if dup!=i:grade='archive';c+=['L009'];fix='Group with '+dup+' by signature; do not conflate different environments.'
 if not a.get('clean'):grade='hold'
 put('Lean',i,f,st,plain,claim,real,grade,c,fix,dict(x,attacks=a,simple=simple,canonical=dup,proof_uses_by_short_name=used[n]))
fix='First verify the reading and every guard independently from bytes. Require clause-specific edits. Credit the matching step separately.'
def z(i,f,st,claim,actual,e,c=(),grade='hold',repair=fix):
 put('Z3',i,f,st,zblind.get(f,'PENDING'),claim,actual,grade,list(c),repair,e)
for (_,r),a,h,y in zip(rows(b/'records.gz'),rows(b/'boxes.gz'),rows(b/'evidence.gz'),rows(b/'lift.gz'),strict=True):
 assert y['receipt']==a['receipt']and y['passed']
 q=r['question'];t=q['template'];assert a['receipt']==h['receipt']==r['receipt'];c=['L014'];assert a['box']=='sat'and a['replay']and a['both']==a['rebound']
 if h['global_same']:c+=['L011']
 if a['both']=='unsat' and not y['core']:c+=['L013']
 if a['trivial']:c+=['L017']
 if not h['permitted_source_hash']:c+=['L018']
 z('kit:'+a['receipt'],'kit:'+t,J([q['domain'],q['rules']]),q['law']+': '+q['hit']+' '+q['scope'],('Two fixed point sets. 'if a['trivial'] else '')+('No eligible value'if t=='impossible' else 'Some hit')+': '+str(a['global_hit'])+' only on supplied '+q['unit']+' domain; no proof two clauses govern that case.',dict(record=r,attack=a,provenance=h,lift=y),c)
for d in [*rows(b/'smt.jsonl'),*rows(b/'additional.jsonl')]:
 f=d.get('family','first:'+P(d['file']).stem);c=['L014','L018'];
 if d['r']=='unsat' and d['erased']=='unsat':d['partial_insensitive']=True
 if d['box']=='unsat':c+=['L012']
 z(f+':'+P(d['file']).stem+':'+str(d['i']),f,d['formula'],d['label'],d['r']+' under literal inequalities only; searched '+(', '.join(d['free']) or 'no non-fixed inputs')+'. No automatic source binding. Equality/background split heuristic.',d,c)
for d in rows(b/'extra-waves.jsonl'):
 f=d['family'];z(f+':'+str(d['id']),f,d['formula'],d['label'],d['r']+' on supplied values only; see formula and controls.',d,['L014','L008','L018'])
M=load(b/'descriptions.json')['map']
for d in rows(b/'method.jsonl'):
 if not d['attacks']:continue
 t=M[d['typ']];c=['L014'];o=d['op']
 if o=='ne':c+=['L017']
 if any(a['status']=='unsat'and not a['slots']for a in d['attacks']):d['partial_insensitive']=True
 z('single:'+d['id'],'single:'+o,J([a['smt']for a in d['attacks']]),t['question'],'Result '+str(d.get('answer'))+' on supplied tuples. Needs: '+t['requires'],d,c)
for d in rows(b/'detect.jsonl'):
 o=d['op'];c=['L014','L008'];
 if o in ['same','unique']:c+=['L017']
 z('detect:'+d['id'],'detect:'+o,J([d['x'],d['y'],o]),'Confirm the extracted flag with Lean.',str(d['b'])+'; comparison only, same operands. Expected example sign generated, not a blind prediction.',d,c)
for path in ['many.jsonl','curves.jsonl']:
 for j,d in enumerate(rows(b/path)):
  if 'task'in d:
   if d['method']not in ('z3','idl','div','exists'):continue
   f='bench:'+d['task']
  else:
   if d['m']=='walk':continue
   f='many:reach'
  z(path+':'+str(j),f,J(d),'Scaling experiment, not an act reading.','Measured run '+('returned' if d['rc']==0 else 'failed or timed out')+'. No inference beyond workload.',d,[],'benchmark','Keep for runtime only; include timeouts.')
dual=collections.defaultdict(list); timings=collections.defaultdict(list)
for d in rows(b/'double.gz'):dual[d['id']].append(d)
for d in rows(b/'routing.gz'):timings[d['id']].append(d)
for r in R:
 d=json.loads(r['evidence']);i=r['id']
 if r['kind']=='Z3' and r['grade']!='benchmark':
  d['routing']=timings.pop(i)
  if not i.startswith('kit:'):
   d['double']=dual.pop(i);assert len(d['double'])==len(d['routing'])
  r['evidence']=J(d)
 compose(r,d)
assert not dual and not timings
for f,rs in families.items():
 put('family',f,f,'See '+str(len(rs))+' individual formulas / records in Z3 rows',rs[0]['reader'],rs[0]['claim'],'; '.join(dict.fromkeys(x['actual'] for x in rs))[:640],rs[0]['grade'],set(c for x in rs for c in x['codes'].split()),rs[0]['repair'],dict(n=len(rs)))
 R[-1]['composition']=J(dict(directions=sorted(set(json.loads(x['composition']).get('direction') for x in rs)),representative_only=json.loads(rs[0]['composition'])))
assert len({x['id'] for x in R})==len(R)
for path,X in [(b/'audit.parquet',R),(arch/'excluded.parquet',[x for x in R if x['grade']=='archive'])]:
 pq.write_table(pa.Table.from_pylist(X),str(path)+'.new',compression='zstd');P(str(path)+'.new').replace(path)
print('counts',collections.Counter(x['kind']for x in R),collections.Counter(x['grade']for x in R));print('pending',set(x['family'] for x in R if 'PENDING'in x['reader']));print('codes',collections.Counter(c for x in R if x['kind']!='family'for c in x['codes'].split()))

S=[]
for series,f in [('v1','compose1.gz'),('v2','compose2test.gz'),('v2early','compose2early.gz'),('vote','compose2vote.gz'),('replay','compose2replay.gz')]+[(x.stem,x.name)for x in sorted(b.glob('wide-*.gz'))]:
 for d in rows(b/f):
  q=d['q'];t=q['kind'];special=''
  if series=='v2'and d['id']==[0,0]:special=' Omits (aa) and (ba) seats.'
  if series=='v1':special={[174,0][0]:' Insurer and broker roles conflated.',183:' Boy/girl disjunction and inclusive age mistranscribed.',133:' Truncated definition.'}.get(d['id'][0],'')
  family='v1:'+t;reader=zblind.get(family,'PENDING')
  if d.get('missing'):special+=' UNREPLAYABLE: unknown input '+str(d['missing'])
  if series in ['vote','replay'] and d['id'][0]==11:special+=' Specialist is defined as a registered veterinary surgeon; the reverse does not follow.'
  if reader=='PENDING':reader='Auditor only; needs blind gloss: '+str(q['test'])[:180]
  if series!='v1'and family in zblind:reader='Same join operation as v1 (reader saw v1 only): '+reader
  S.append(dict(id=series+':'+str(d['id']),family=series+':'+t,statement=J(q),reader=reader,claim='Screen for '+t,actual=str(d['both'])+' vs '+q['target']+'; open case, not a verdict.'+special,grade='hold',codes='L014'+(' L015' if d['unbound']and not d.get('missing')else ' TRACE'if d.get('missing')else '')+(' L013 L002' if d['zero']else '')+(' L001' if special and series in ['v1','v2'] else ''),repair='Bind unresolved conditions; check actors and all items.',evidence=J(d)))
from gloss15 import apply;apply(S)
pq.write_table(pa.Table.from_pylist(S),b/'followup.parquet',compression='zstd');print('supplement',len(S),collections.Counter(r['family']for r in S if 'PENDING'in r['reader']))
