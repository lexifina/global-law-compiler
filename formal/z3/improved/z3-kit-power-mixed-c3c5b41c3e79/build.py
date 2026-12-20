"""replay exact queue IDs. No submission to admission."""
import json,sys,subprocess,gzip,copy
from collections import Counter,defaultdict
from pathlib import Path as P
from functools import lru_cache
sys.path[:0]=['.','../tools','../../../../kit/formal','../../../standard']
import pyarrow.parquet as pq, pyarrow as pa
pa.set_cpu_count(1);pa.set_io_thread_count(1)
import schema,replay,score,mixed_plain1 as m,single_field1 as single,typed_controls1 as controls
import power_contrast1 as t,power_spans1 as span
assert __debug__
RUN='proofimp-z3-20261217-0710'; root=P('../../..');reg=root/'register';std=root/'standard'
ids=P('ids').read_bytes();assert span.H(ids)=='c3c5b41c3e790bc9b0542d7d676a23d3e36ae0be31aa7dc945706a8d69d12114'
I=ids.decode().splitlines();S=set(I);assert len(S)==len(I)==202
catalog=json.loads(P('defects.json').read_bytes());assert sorted(catalog)==['L%03d'%j for j in range(1,20)]
Q=subprocess.check_output([sys.executable,'-B',std/'lookup.py'],input=ids);assert P('quality.jsonl').read_bytes()==Q
quality=list(map(json.loads,Q.splitlines()));assert [s['id'] for s in quality]==I

def read(n):
 p=reg/n;assert span.H(p.read_bytes())==score.PIN[n]
 if n.endswith('.parquet'):
  a=pq.read_table(p,filters=[('id','in',I)],use_threads=False).to_pylist()
 else:
  a=[]
  with gzip.open(p,'rb') as f:
   for b in f:
    if b'kit:' not in b:continue
    v=json.loads(b)
    if v['id'] in S:a.append(v)
 d={v['id']:v for v in a};assert len(a)==len(d) and set(d)<=S
 return d
A=read('audit.parquet');B=read('tiers.parquet');U=read('../repair/route4.gz');Y=read('../repair/direct6.gz');assert set(A)==set(B)==set(U)==S and not Y

def source(i,s):
 a,b,u=A[i],B[i],U[i];e=json.loads(a['evidence']);L=e['lift'];z=e['record'];q=schema.verify(z,'z3',i[4:]);schema.check(q)
 f=a['family'];assert f==b['family']=='kit:power' and q['template']=='power' and q['domain']==[0,1]
 assert json.loads(a['statement'])==[q['domain'],q['rules']] and all('kit:'+e[k]['receipt']==i for k in ('attack','lift','provenance'))
 assert b['original']==sorted(a['codes'].split()) and b['remaining']==['L014'] and b['group']=='solver' and a['grade']!='archive'
 assert L['box']=='sat' and L['passed'] and L['ok'] and e['attack']['box']=='sat' and L['point_xor']=='unsat'
 assert u['statement_sha']==span.H(a['statement'].encode()) and u['family']==f and not u['prior_L017']
 assert u['query']==e['attack']['both']==L['second']==L['fixed'] and u['reported']==e['attack']['global_hit']==(u['query']=='sat')
 # score.legacy/route restricted to the exact 202 and scored by official row incl sealed3 comparison.
 v=score.row(i,'z3',f,b['remaining'],b['original'],'unverified',dict(unique='L009' not in b['remaining'],L012=L['box']=='sat' and L['passed'] and L['ok'] and 'L012' not in b['remaining']),'audit.parquet',score.record([a,b]))
 v.update(digits_only=False,receipt=None,diagnostic='plain',query=[u['query']],evidence=score.record([v['evidence'],u,None]));assert v==s
 return q,e,dict(original_id=i,record=z,audit_statement=a['statement'],audit_claim=a['claim'],audit_actual=a['actual'],attack=e['attack'],lift=L,provenance=e['provenance'],tier=b,route=u,audit_digest=score.record(a))

@lru_cache(None)
def sensitivities(encoded):return single.profile(t.T,t.D,json.loads(encoded),t.valid,t.check)

counts=Counter();dist=defaultdict(Counter);seen={};instances={};arrays={};canon={};subjects=defaultdict(dict);files=set()
manifest=[];sources=[];cards=[];attests=[]

def classify(i,q,e,s):
 d=q['doc'];r=q['rules'];w=q['twin']['rules'];part=d['part'];L=e['lift'];V=e['provenance'];a=e['attack']
 for z in (r,w):
  assert [u['when'] for u in z['acts']]==[[0,0],[1,1]] and all(g['when']==[0,1] for g in z['grants'])
  assert z['acts'][0]['actor']==z['grants'][0]['actor']
  assert len(z['grants'])==len({g['actor'] for g in z['grants']})
  assert tuple(x['actor'] not in {g['actor'] for g in z['grants']} for x in z['acts'])==t.hits(z)
  t.check('power',t.D,z)
 bits=t.hits(r);wb=t.hits(w);assert bits[0]==wb[0]==False and bits[1]!=wb[1] and q['twin']['x']==1
 assert {f['x']:f['hit'] for f in q['decided']}==dict(enumerate(bits))
 assert bool(any(bits))==a['global_hit'] and any(wb)==V['global_twin'] and not V['global_same']
 assert a['opposite']==a['erased']=='sat' and L['erased']==['sat','sat'] and L['w']==(1 if any(bits) else None)
 assert (part=='packet')==('L018' in s['original'])==(not V['permitted_source_hash'])
 if part=='packet':
  assert V['src']==V['second']=='unlocated' and r['acts']==w['acts'] and w['grants']==r['grants']+[dict(actor=r['acts'][1]['actor'],when=[0,1])]
 else:
  assert V['src']=='match' and V['second']==('match' if q['second'] else 'single') and w['grants']==r['grants']
  assert {r['acts'][1]['actor'],w['acts'][1]['actor']}=={'private association',r['grants'][0]['actor']}
 evidence=span.inspect(q);counts[part]+=1;dist[part][d['cc']]+=1
 if part=='national':
  k=(d['cc'],bits);topic=evidence['topic'];assert topic not in subjects[k];subjects[k][topic]=(i,q,evidence)
  for mark in evidence['marks'].values():files.add(mark['doc']);counts['anchors']+=1
 return bits,wb,evidence

def attacks(i,q,e,bits,wb):
 r=q['rules'];w=q['twin']['rules'];a=t.adversary(r);b=t.adversary(w);challenge=t.challenge(r,w)
 good,bad=(r,w) if any(wb) else (w,r)
 def matches(clean,fault):return t.hits(clean)==(False,False) and t.hits(fault)==(False,True)
 assert matches(good,bad) and not matches(bad,good)
 fields=sensitivities(m.enc(r));twin=sensitivities(m.enc(w));drop=e['lift']['drop'];assert fields.keys()==drop.keys()
 assert set(drop.values())<= {'sat','unsat'}
 for side,fs,adv in [('base',fields,a),('twin',twin,b)]:
  dist[side+'_fields'].update(v['effect'] for v in fs.values());dist[side+'_drop'].update(v['change'] for v in adv['drops'].values())
  counts[side+'_excluded_empty']+=sum(not v['schema'] for v in adv['drops'].values())
 for k,p in fields.items():
  dist['lift_drop_vs_effect'][drop[k]+'_'+p['effect']]+=1
  if not any(bits):assert (p['effect']=='global')==(drop[k]=='sat')
 for key in ('pass_both','pass_four'):dist[key].update(challenge[key])
 dist['extra_count'][len(challenge['supplement'])]+=1
 assert challenge['predicted']==[t.hits(challenge[k]) for k in ('erased_clean','erased_fault')]
 return dict(original_id=i,slots=bits,twin_slots=wb,background=dict(x=0,domain=q['domain'],schema_valid=True),
             explain=[t.point_text(u,x) for u in (r,w) for x in t.D],expected_clean='base' if not any(bits) else 'twin',
             swapped_fails=True,base=a,twin=b,base_fields=fields,twin_fields=twin,controls=challenge)

def audit(i,s,e,q,card,spans):
 z=e['record'];prior=seen.setdefault(z['id'],i);same=prior!=i
 if same:
  assert instances[prior]['question']==q and instances[prior]['locked_at']!=z['locked_at'];counts['duplicate_receipts']+=1
 instances[i]=z
 # Normalise exactly on these schemas: one match at 0, missing or supported at 1, other grant labels are distinct.
 key=m.enc([q['domain'],q['rules']]);plain=arrays.setdefault(key,i)
 shape=(len(q['rules']['grants']),card['slots'][1]);pattern=canon.setdefault(shape,i)
 dist['shape'][str(shape)]+=1;dist['query'].update(s['query']);dist['codes'].update(s['original']);dist['failed'].update(s['failed'])
 dist['verified'].update(s['verified'])
 codes={k:('remaining' if k in s['remaining'] else 'original' if k in s['original'] else 'verified' if k in s['verified'] else 'not verified') for k in catalog}
 method='mixed_plain1.runs:power'; packet=spans['kind']=='packet'
 detail=('Grant label is appended by twin; no certified packet location.' if packet else 'Twin toggles the proposed body. Subject substitution leaves arrays invariant.')
 why='L014. Supplied membership on two fixed ticks; whole decision reduces to checking slot 1 against the grant set. '+detail
 if same:why+=' Same sealed question as '+prior+' with a different receipt timestamp.'
 angles={
 'faithfulness':['block',spans['reason']],
 'reuse':['block',f'Searched question seal excluding time, exact arrays and label-isomorphic shapes in batch, route4 and tools: use {method}, first shape {pattern}.'],
 'generality':['block','No residual search: the grant list spans both slots and the first label is always supported.'],
 'robustness':['changes needed','Row permutation, consistent relabel and reflection pass. Both twins miss '+', '.join(card['controls']['pass_both'])+'; see supplemental controls.'],
 'scope':['block',('Citation label inventory' if packet else 'Direct competence with conditions stipulated')+' is an input regression, not a law-derived conflict test.']}
 ma=dict(original_id=i,new_id=None,template='power',disposition='retired_plain',plain_check_id=method,question_id=z['id'],
  same_question_first=prior,same_input_first=plain,shape_first=pattern,why=why,change='Replaced query by exact set difference. Added typed edit classes, source limits, row deletions and distinguishing probes.',
  q_before=s['q'],q_after=s['q'],excellent_before=s['excellent'],excellent_after=s['excellent'],gates={k:s[k] for k in ['verified','failed']},points=s['points'],official_unchanged=s,
  defects=codes,reviewer=RUN+' (lane diagnostic only)',angles=angles,evidence=dict(card=score.record(card),source_check=score.record(spans)))
 counts['manifest_attacks']+=controls.test_gate(ma,s,i,I[0] if i!=I[0] else I[-1]);return ma

def contrasts():
 # Replace topic only by the other actual topic; hold all computational inputs fixed.
 for (cc,bits),v in subjects.items():
  assert len(v)==2
  for topic,(i,q,sp) in v.items():
   other,=set(v)-{topic};j,u,ep=v[other];a=copy.deepcopy(q);a['scope']=other+q['scope'][len(topic):];schema.check(a)
   assert a['scope']==u['scope'] and a['rules']==u['rules'] and q['doc']==u['doc'] and q['second']==u['second']
   assert sp['marks']['topic']!=ep['marks']['topic'] and A[i]['statement']==A[j]['statement'] and t.hits(a['rules'])==bits
   attests.append(dict(original_id=i,topic=topic,changed=other,other_id=j,statement_sha=span.H(A[i]['statement'].encode()),same_answer=True))
 assert len(attests)==20

def emit(name,data):
 b=(''.join(m.enc(a)+'\n' for a in data)).encode() if type(data)==list else (json.dumps(data,indent=2,sort_keys=True)+'\n').encode()
 if sys.argv[1]=='create':
  with open(name,'xb') as f:f.write(b)
 else:assert sys.argv[1]=='check' and P(name).read_bytes()==b,name

if __name__=='__main__':
 for i,s in zip(I,quality,strict=True):
  q,e,src=source(i,s);bits,wb,sp=classify(i,q,e,s);card=attacks(i,q,e,bits,wb)
  manifest.append(audit(i,s,e,q,card,sp));sources.append(dict(src,anchors=sp));cards.append(card)
 contrasts();assert len(seen)==142 and len(arrays)==40 and len(files)==6
 counts.update(items=len(I),question_seals=len(seen),typed_inputs=len(arrays),shapes=len(canon),files=len(files),scope_substitutions=len(attests),
               sensitivity_hits=sensitivities.cache_info().hits,sensitivity_misses=sensitivities.cache_info().misses,probe_hits=t.cover.cache_info().hits,
               probe_misses=t.cover.cache_info().misses,retired=len(I),excellent_before=0,excellent_after=0,errors_found=0)
 for name,data in [('sources',sources),('cards',cards),('subjects',attests),('manifest',manifest)]:emit(name+'.jsonl',data)
 emit('summary.json',dict(counts=counts,dist=dist));print(counts)
