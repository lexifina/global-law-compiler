"""Internal plain-code retirement bench, no legal inference.
From group directory: /data/lint/venv/bin/python ../tools/circle1.py freeze|plan|finish
"""
from pathlib import Path as P
import sys,json,hashlib,collections,copy
assert __debug__
def enc(x): return json.dumps(x,separators=(',',':'),sort_keys=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(P(p).read_bytes())
def save(p,s):
 b=s.encode(); path=P(p)
 if path.exists():assert path.read_bytes()==b,p
 else:
  tmp=P(p+'.new');tmp.write_bytes(b);tmp.rename(path)
G=load('group.json'); ids=G['ids']; assert len(set(ids))==len(ids)==G['items']
assert G['group'].endswith(sha(('\n'.join(ids)+'\n').encode())[:12])
base=P('../../..')
def freeze():
 import pyarrow as pa,pyarrow.parquet as pq
 pa.set_cpu_count(1);pa.set_io_thread_count(1); files={}
 def read(path):
  b=(base/(path+'.parquet')).read_bytes();files[path]=sha(b)
  if path!='quality':assert files[path]==G['files'][path]
  z=pq.read_table(pa.BufferReader(b),filters=[('id','in',ids)],use_threads=False).to_pylist();assert len(z)==len(ids)
  return {r['id']:r for r in z}
 Q=read('quality'); A=read('register/audit'); out=[]
 for i in ids:
  a=A[i];q=Q[i];assert q['family']==a['family']=='kit:circle' and q['q']==0 and not q['excellent'] and q['version'] in ('v1','v3')
  d,r=json.loads(a['statement']); e=json.loads(a['evidence']); rec=e['record'];u=rec['question'];t=u['twin'];l=e['lift'];b=e['attack'];v=e['provenance']
  assert i=='kit:'+rec['receipt'] and all(y['receipt']==rec['receipt'] for y in [v,l,b]);assert u['domain']==d==[0,1] and r==u['rules'] and u['unit']=='scenario'
  assert sorted(a['codes'].split())==q['original'];assert q['remaining']==['L014']
  assert q['query']==[b['both']]==[l['fixed']] and q['diagnostic']=='plain'
  out.append(dict(id=i,quality=q,record_sha256=sha(enc(a).encode()),cc=u['doc']['cc'],provenance=[v['src'],v.get('second')],
    statement=[d,r],twin=t,worked=[[x['x'],x['hit']] for x in u['decided']],
    old_attack={k:b[k] for k in ['example','opposite','both','box','erased','erased_opposite','twin']},
    old_lift={k:l[k] for k in ['fixed','second','drop','w','box','erased','erased_axis','point_xor']}))
 for k in ['standard/q.py','STANDARD.md','register/lift.py','../kit/formal/solver.py']:files[k]=sha((base/k).read_bytes())
 save('sources.json',enc(dict(files=files,rows=out))+'\n');print(files)
if sys.argv[1]=='freeze':freeze();sys.exit()
rows=load('sources.json')['rows'];assert [r['id'] for r in rows]==ids
# A complete source-independent check of the two-point encoding, not of its reading.
def plain(rules):
 assert list(rules)==['steps'] and rules['steps'];res=[]
 for x in range(2):
  pair=[0,1];reset=False;parity=False
  for step in rules['steps']:
   assert sorted(step)==['no','otherwise','yes'] and step['otherwise'] in ('copy','invert')
   for k in ['yes','no']:
    assert all(type(a)==type(b)==int and a<=b for a,b in step[k])
   def active(k):return any(a<=x<=b for a,b in step[k])
   if active('yes'):pair=[1,1];reset=True
   elif active('no'):pair=[0,0];reset=True
   elif step['otherwise']=='invert':pair=[1-i for i in pair]
   parity^=step['otherwise']=='invert'
  fix=[i for i,y in enumerate(pair) if i==y];assert len(fix)==(1 if reset else 0 if parity else 2)
  res.append(fix)
 return res
def sat(b):return 'sat' if b else 'unsat'
def sign(p):return sat(any(len(f)!=1 for f in p))
# SMT cross-check: integer scenario variable; solve from fixed point existence counts.
def op(name,*args):return '('+name+' '+' '.join(args)+')'
def And(args):return op('and',*args) if args else 'true'
def Or(args):return op('or',*args) if args else 'false'
def neg(x):return op('not',x)
def build(r):
 lines=['(reset)','(set-logic QF_LIA)','(declare-const x Int)'];tags=[];facts={};guards={};struct=[];paths=[]
 def slot(k,v):
  ty='Bool' if type(v)==bool else 'Int'; assert type(v) in (bool,int) and (ty=='Bool' or v>=0)
  if k not in facts:lines.append(f'(declare-const {k} {ty})')
  facts[k]=op('=',k,str(v).lower());return k
 for j,s in enumerate(r['steps']):
  f=slot('flip'+str(j),s['otherwise']=='invert');ab=[]
  for side in ['yes','no']:
   g=[]
   for n,(a,b) in enumerate(s[side]):
    k=f'{side}{j}_{n}';lo=slot(k+'_from',a);hi=slot(k+'_to',b)
    struct.append(op('<=',lo,hi));guards[k]=[k+'_from',k+'_to'];g.append(And([op('<=',lo,'x'),op('<=','x',hi)]))
   ab.append(Or(g))
  paths.append((*ab,f))
 def fixed(v):
  y=v
  for yes,no,f in paths:y=op('ite',yes,'true',op('ite',no,'false',op('xor',y,f)))
  return op('=',v,y)
 hit=op('=',fixed('true'),fixed('false'));domain={'lower':'(<= 0 x)','upper':'(<= x 1)'}
 def ask(tag,expr,omit=(),axis=True):
  a=list(struct)+[v for k,v in {**facts,**(domain if axis else {})}.items() if k not in omit]+[expr]
  lines.extend(['(push 1)','(assert '+And(a)+')','(check-sat)','(pop 1)']);tags.append(tag)
 ask('background','true'); ask('hit',hit);ask('unique',neg(hit))
 for x in ['0','1']:
  for v in ['true','false']:ask(x+':'+v,And([op('=','x',x),fixed(v)]))
 for key in sorted([*facts,*domain]):ask('drop:'+key,hit,[key])
 for key,slots in guards.items():ask('free-pair:'+key,hit,slots)
 for axis in (True,False):
  ask('erase:'+str(axis)+':hit',hit,facts,axis);ask('erase:'+str(axis)+':unique',neg(hit),facts,axis)
 return lines,tags
# Controlled variants made without consulting stored statuses. Each id retains provenance separately.
def variants(s):
 r=s['statement'][1]; t=s['twin']['rules']; x=s['twin']['x']; assert x in (0,1)
 yield 'original',r
 yield 'suppliedTwin',t
 # Clean control: one explicit override in each scenario. Remove one, so exactly that point loses uniqueness.
 clean={'steps':[dict(yes=[[1,1]],no=[[0,0]],otherwise=r['steps'][0]['otherwise'])]}
 for name,j in [('clean',None),('plant',x)]:
  b=copy.deepcopy(clean)
  if j!=None:b['steps'][0]['yes' if j else 'no']=[]
  yield name,b
 # independent mutant on original: swap polarity of every fallback one at a time
 for j,s0 in enumerate(r['steps']):
  a=copy.deepcopy(r);a['steps'][j]['otherwise']='invert' if s0['otherwise']=='copy' else 'copy'
  yield 'flip'+str(j),a
  for k in ('yes','no'):
   for n in range(len(s0[k])):
    a=copy.deepcopy(r);del a['steps'][j][k][n];yield 'remove'+str(j)+k+str(n),a
  a=copy.deepcopy(r);del a['steps'][j];yield 'omitStep'+str(j),a
 a=copy.deepcopy(r);a['steps']+= [dict(yes=[],no=[],otherwise='copy')];yield 'identity',a
 # Make the opposite GLOBAL result on the original while preserving the steps and fallbacks.
 a=copy.deepcopy(r);p=plain(r);holes=[j for j in (0,1) if len(p[j])!=1]
 if holes:a['steps'][-1]['yes'] += [[j,j] for j in holes]
 else:
  for z in a['steps']:z['yes']=[];z['no']=[]
 yield 'forceOpposite',a

def key(r):return sha(enc(r).encode())
def calc(r):return plain(r) if r['steps'] else [[0,1],[0,1]] # empty composition identity
matrix={};forms={}
for s in rows:
 bucket=matrix[s['id']]={}
 for label,r in variants(s):
  k=key(r);bucket[label]=k; assert forms.setdefault(k,r)==r
script=['(set-option :print-success false)'];plan={}
for k,r in sorted(forms.items()):
 lines,tags=build(r);plan[k]=dict(steps=r['steps'],tags=tags,expected_fixed_points=calc(r));script.extend(['; '+k,*lines])
script.append('(exit)')
save('plan.json',enc(plan)+'\n');save('controls.smt2','\n'.join(script)+'\n')
if sys.argv[1]=='plan':
 print('Variants, unique formulas, checks:',sum(map(len,matrix.values())),len(plan),sum(len(u['tags']) for u in plan.values()));sys.exit()
assert sys.argv[1]=='finish'
def decode(name,order):
 out=P(name+'.out').read_text().splitlines(); assert set(out)=={'sat','unsat'};offset=0;ret={}
 for k in order:
  tags=plan[k]['tags'];end=offset+len(tags);assert len(set(tags))==len(tags)
  ret[k]=dict(zip(tags,out[offset:end],strict=True));offset=end
 assert offset==len(out);return ret
obs=decode('controls',plan);assert obs==decode('reordered',reversed(plan))
for k,r in forms.items():
 p=calc(r);z=obs[k];assert z['background']=='sat' and z['hit']==sign(p) and z['unique']==sat(any(len(f)==1 for f in p))
 for j,f in enumerate(p):
  for n in range(2):assert z[f'{j}:{str(bool(n)).lower()}']==sat(n in f)
 if not r['steps']:continue
 for tag,val in z.items():
  if tag.startswith(('drop:','free-pair:')) and z['hit']=='sat':assert val=='sat'
# Preserve per-ID statistics even though only exact encodings were shared.
counts=collections.Counter(); reps={};freq=collections.Counter(v['original'] for v in matrix.values());manifest=[]
for s in rows:
 i=s['id'];q=s['quality'];v=matrix[i];k=v['original'];p=calc(forms[k]);z=obs[k];h=z['hit'];old=s['old_attack'];l=s['old_lift'];w=s['twin']['x']
 assert h==l['fixed']==l['second']==old['both'] and old['opposite']==z['unique'] and l['box']==old['box']==z['background']=='sat'
 assert l['point_xor']=='unsat'
 assert l['erased']==[z['erase:True:'+j] for j in ['hit','unique']]==[old['erased'],old['erased_opposite']]==['sat','sat']
 assert l['erased_axis']==[z['erase:False:'+j] for j in ['hit','unique']]==['sat','sat']
 drops={j[5:]:val for j,val in z.items() if j.startswith('drop:')};assert l['drop']=={j:val for j,val in drops.items() if j not in ('lower','upper')}
 for ex in [old['example'],l['w']]:assert (h=='unsat' and ex is None) or (h=='sat' and ex in (0,1) and len(p[ex])!=1)
 assert s['worked']==[[x,len(p[x])!=1] for x in range(2)]
 results={j:obs[key]['hit'] for j,key in v.items()};twin=calc(forms[v['suppliedTwin']]);assert (len(twin[w])==1)!=(len(p[w])==1)
 assert results['suppliedTwin']==results['forceOpposite']!=h and results['identity']==h and old['twin'] is True
 assert results['clean']=='unsat' and results['plant']=='sat'
 assert [j for j,f in enumerate(calc(forms[v['plant']])) if len(f)!=1]==[w]
 assert calc(forms[v['identity']])==p
 for label,sk in v.items():
  if label.startswith('flip'):
   assert results[label]==h
   counts['fallback_toggles']+=1
   if calc(forms[sk])!=p:counts['point_change_hidden_by_global_bit']+=1
  if label.startswith(('remove','omitStep')):
   ky='guard' if label.startswith('remove') else 'step';counts[ky+'_deletions']+=1;counts[ky+'_deletions_changed_global']+=int(results[label]!=h)
 for j,val in drops.items():
  family='axis' if j in ('lower','upper') else 'slot';counts[family+'_drops']+=1;counts[family+'_drops_changed_global']+=int(h!=val)
 for tag,val in z.items():
  if tag.startswith('free-pair:'):counts['paired_frees']+=1;counts['paired_frees_changed_global']+=int(h!=val)
 counts[h]+=1;counts['historical_L018']+=int('L018' in q['original']);counts['erasures_both_sat']+=1;counts['supplied_twin_swaps']+=1
 counts['planted_controls']+=1;counts['clean_controls']+=1;counts['identity_stable']+=1
 def text(f):return ['neither start returns to itself','only '+('true' if f==[1] else 'false')+' returns to itself','both starts return to themselves'][len(f)]
 summary='; '.join(f'Scenario {j}: '+text(f) for j,f in enumerate(p))+'.'
 counts['multiple']+=int([0,1] in p); counts['none']+=int([] in p)
 # A new proof ID would imply a replacement proof. Plain-check IDs are instead content addressed.
 score={j:q[j] for j in ['version','q','excellent','failed','points','remaining','verified','evidence']}
 assert score['q']==q.get('v1_q',0)==q.get('v2_q',0)==0 and not any(score['points'].values())
 assert 'audit' in score['failed'] and {'strength','search'}<=set(score['failed'])
 manifest.append(enc(dict(original_id=i,new_id=None,check_id='plain:bool2:'+k,action='retire',before=score,after=score,
  score_status='frozen incumbent; no new proof to score',why='Both scenarios decidable by interval union. Reset forces uniqueness, otherwise fallback parity gives zero or two. Same reading L014. See REVIEW.md.',
  change='Replace solver routing with plain fixed-point table. Keep both cardinalities; test deletion, mutation and erasure.',
  source=s['record_sha256'],country=s['cc'],same_formula_group_sample=reps.setdefault(k,i),same_formula_count=freq[k],
  variants=v,global_results=results,free=drops,paired={j:val for j,val in z.items() if j.startswith('free-pair:')},fixed_points=p,explanation=summary,
  original_codes=q['original'],review='REVIEW.md',background={'x':0,'rule_values':k})))
counts.update(dict(items=len(rows),canonical=len(freq),countries=len(set(s['cc'] for s in rows)),actual_checks_per_order=sum(map(len,obs.values())),variants=sum(map(len,matrix.values())),distinct_forms=len(obs)))
print(enc(counts));save('observations.json',enc(obs)+'\n');save('manifest.jsonl','\n'.join(manifest)+'\n');save('summary.json',enc(counts)+'\n')
