"""inputs restricted to 126 IDs. Read-only except explicit create."""
import sys,subprocess,copy,re,json,gzip
from pathlib import Path as P
from collections import defaultdict, Counter
sys.path[:0]=['.','../tools','../../../../kit/formal','../../../standard']
import pyarrow as pa,pyarrow.parquet as pq,score,schema
import band_probe1 as test,band_budget1 as budget,typed_controls1 as ctrl,mixed_plain1 as m
from band_budget1 import H
assert __debug__ and sys.argv[1:] in [['create'],['check']]
root=P('../../..');reg=root/'register';std=root/'standard'
assert H((root/'STANDARD.md').read_bytes())=='75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110'
ids=P('ids').read_bytes();assert H(ids)=='c34cd1ef036555d5c327015775d8a35dbf2fbbda37e99ddb60bf2ccbd53034c0'
I=ids.decode().splitlines();S=set(I);assert len(S)==len(I)==126 and json.load(open('ids.json'))==I
catalog=json.load(open('defects.json'));assert set(catalog)=={'L%03d'%i for i in range(1,20)}
Q=subprocess.check_output([sys.executable,'-B',std/'lookup.py'],input=ids);assert Q==P('quality.jsonl').read_bytes()
quality=list(map(json.loads,Q.splitlines()));assert [s['id'] for s in quality]==I
budget.check()

def read(n):
 p=reg/n;assert H(p.read_bytes())==score.PIN[n]
 if n.endswith('.parquet'):a=pq.read_table(p,filters=[('id','in',I)],use_threads=False).to_pylist()
 else:
  a=[]
  with gzip.open(p,'rb') as f:
   for b in f:
    if b'kit:' in b and (v:=json.loads(b))['id'] in S:a.append(v)
 d={v['id']:v for v in a};assert len(a)==len(d) and set(d)<=S
 return d
A=read('audit.parquet');B=read('tiers.parquet');U=read('../repair/route4.gz');Y=read('../repair/direct6.gz');assert set(A)==set(B)==set(U)==S and not Y

def source(i,s):
 a,b,u=A[i],B[i],U[i];e=json.loads(a['evidence']);L=e['lift'];z=e['record'];q=schema.verify(z,'z3',i[4:]);schema.check(q)
 f=a['family'];assert f==b['family']=='kit:bands' and q['template']=='bands' and q['second'] is None
 assert json.loads(a['statement'])==[q['domain'],q['rules']] and all('kit:'+e[k]['receipt']==i for k in ('attack','lift','provenance'))
 assert b['original']==sorted(a['codes'].split()) and b['remaining']==['L014'] and b['group']=='solver' and a['grade']=='hold'
 assert L['box']=='sat' and L['passed'] and L['ok'] and e['attack']['box']=='sat' and L['point_xor']=='unsat'
 assert u['statement_sha']==H(a['statement'].encode()) and u['family']==f and not u['prior_L017']
 assert u['query']==e['attack']['both']==L['second']==L['fixed'] and u['reported']==e['attack']['global_hit']==(u['query']=='sat')
 v=score.row(i,'z3',f,b['remaining'],b['original'],'unverified',dict(unique='L009' not in b['remaining'],L012=L['box']=='sat' and L['passed'] and L['ok'] and 'L012' not in b['remaining']),'audit.parquet',score.record([a,b]))
 v.update(digits_only=False,receipt=None,diagnostic='plain',query=[u['query']],evidence=score.record([v['evidence'],u,None]));assert v==s
 return q,e,dict(original_id=i,record=z,audit_statement=a['statement'],audit_claim=a['claim'],audit_actual=a['actual'],attack=e['attack'],lift=L,provenance=e['provenance'],tier=b,route=u,audit_digest=score.record(a))

C=Counter();D=defaultdict(Counter);files=set();locs=set();arrays={};pairs={};seen={};first={};sources=[];cards=[];manifest=[]

def inspect(q,e,s):
 d=q['doc'];f=d['file'];p=(P('/data/lint')/f).resolve();v=e['provenance'];part=d['part'];C[part]+=1;D['cc'][d['cc']]+=1
 assert p.is_relative_to(P('/data/lint')/{'national':'corpora','local':'local/corpora','sub':'sub/corpora'}[part]);files.add(f);locs.add((f,d['prov_id']))
 assert (part!='national')==('L018' in s['original'])==(not v['permitted_source_hash'])==(v['src']=='unlocated')
 data=p.read_bytes();a=d['start'];b=d['end'];assert H(data)==d['sha'] and 0<=a<b<=len(data)
 def interval(i,j):
  assert a<=i<j<=b;return dict(start=i,end=j,sha=H(data[i:j]))
 text=data[a:b].decode();out=dict(file=f,full=H(data),window=interval(a,b),binding=False)
 g=re.search(r'near (\d+):(\d+)',q['scope']);i=a;j=b
 if g:
  u,w=map(int,g.groups());assert 0<=u<w<=len(text)
  i=a+len(text[:u].encode());j=a+len(text[:w].encode());assert data[i:j].decode()==text[u:w]
  out.update(char_projection=interval(i,j),raw_offset_diff=(i!=a+u or j!=a+w))
  C['candidate_windows']+=1;C['raw_offset_diff']+=out['raw_offset_diff']
  C['no_ascii_digits']+=not re.search(rb'[0-9]',data[i:j])
 # Strict standalone decimal matches only; location is not interpretation, especially for units and transforms.
 marks=defaultdict(list)
 for z in re.finditer(r'(?<!\w)[0-9]+(?!\w)',data[i:j].decode()):
  t=z[0];k=i+len(data[i:j].decode()[:z.start()].encode());assert data[k:k+len(t)]==t.encode();marks[t].append(interval(k,k+len(t)))
 args={n:m.get(q['rules'],p) for n,p,_ in m.fields('bands',q['rules'])};args.update(zip(['domain_lo','domain_hi'],q['domain']))
 out['literal']={n:marks[str(t)] for n,t in args.items()};D['literal_slots'].update('absent' if not x else 'ambiguous' if len(x)>1 else 'one' for x in out['literal'].values())
 C['all_present']+=all(out['literal'].values());C['all_unique']+=all(len(x)==1 for x in out['literal'].values())
 # Threat: replacing only source or unit changes authentication but not arrays.
 for key in ('sha','unit'):
  z=copy.deepcopy(e['record']);r=z['question']
  if key=='sha':r['doc']['sha']='0'*64
  else:r['unit']='uninterpreted'
  schema.check(r);assert [r['domain'],r['rules']]==json.loads(A[s['id']]['statement'])
  try:schema.verify(z,'z3',s['id'][4:])
  except ValueError:C['seal_rejects']+=1
  else:raise AssertionError(key)
 return out
def review(i,q,e,s):
 l=e['lift'];v=e['provenance'];r=q['rules'];w=q['twin']['rules'];d=q['domain'];x=q['twin']['x'];a=e['attack']
 base,twin=[test.describe(d,rules) for rules in [r,w]];hit=bool(base['answer']);assert hit==a['global_hit'] and bool(twin['answer'])==v['global_twin']!=hit and not v['global_same']
 assert a['erased']==a['opposite']=='sat' and l['erased']==['sat','sat']
 assert all(test.at(h['x'],base['answer'])==h['hit'] for h in q['decided'])
 bad,good=(base,twin) if hit else (twin,base)
 def detects(p,n):return test.at(x,p['answer']) and not n['answer']
 assert detects(bad,good) and not detects(good,bad)
 if hit:
  assert test.at(l['w'],base['answer']);C['nonfirst_lift']+=l['w']!=base['answer'][0][0]
 else:assert l['w'] is None and set(l['core'])==set(l['drop'])
 assert {n:'v_'+n+' == '+str(m.get(r,p)) for n,p,_ in m.fields('bands',r)}==l['facts']
 assert set(l['drop'])==set(base['fields']) and set(l['drop'].values())=={'sat'}
 assert all(z['effect']=='global' for z in good['fields'].values())
 assert sum(z['effect']=='global' for z in bad['fields'].values())==2
 for k,z in [('base',base),('twin',twin)]:
  D[k][z['kind']]+=1;D[k+'_drop'].update(v['effect'] for v in z['drop']);D[k+'_free'].update(v['effect'] for v in z['fields'].values())
 for n,f in base['fields'].items():D['historical_drop'][l['drop'][n]+'_'+f['effect']]+=1
 challenge=test.probes(d,r,w);D['survival'].update(challenge['pass_both']);D['supplement'][len(challenge['minimal'])]+=1
 repair,=bad['repair'];idx=repair['first'];D['min_cuts'][repair['count']]+=1;D['min_budget'][repair['radius']]+=1
 clean_rows=(w if hit else r)['rows'];cut=clean_rows[idx][1];optimal=repair['cuts'][0]<=cut<=repair['cuts'][1]
 C['nonoptimal_twin_edit']+=not optimal
 changed=[p for n,p,k in m.fields('bands',r) if m.get(r,p)!=m.get(w,p)];assert len(changed)==1
 C['missing_on_decided']+=hit and not any(z['hit'] for z in q['decided'])
 return dict(original_id=i,background=dict(x=d[0],valid=True),base=base,twin=twin,swapped_fails=True,
  edited=changed[0],clean_cut=cut,minimum_uniform_movement=optimal,probes=challenge,span=inspect(q,e,s))

def decision(i,q,e,s,card,src):
 z=e['record'];prior=seen.setdefault(z['id'],i);same=i!=prior
 if same:assert first[prior]['question']==q and first[prior]['locked_at']!=z['locked_at']
 first[i]=z;key=m.enc([q['domain'],q['rules']]);plain=arrays.setdefault(key,i);pair=pairs.setdefault(m.enc([q['domain'],q['rules'],q['twin']['rules']]),i)
 D['original'].update(s['original']);D['failed'].update(s['failed']);D['query'].update(s['query'])
 why='L014. Exactly-one on supplied integer rows reduces to sorting and testing adjacent endpoints. A full document digest is not a second reading of the unit, guards, domain, bounds or defaults.'
 if same:why+=' Same question seal as '+prior+'.'
 codes={k:('remaining' if k in s['remaining'] else 'original' if k in s['original'] else 'verified' if k in s['verified'] else 'not verified') for k in catalog}
 angles=dict(faithfulness=['block','Replacing unit leaves the statement unchanged. No independent field bindings.'],reuse=['block','Already plain in route4; use mixed_plain1.runs:bands. First identical array '+plain],generality=['block','One supplied integer axis. The local cut calculation is an array diagnostic only.'],robustness=['changes needed','Twins miss '+', '.join(card['probes']['pass_both'])+'; see distinguishing probes.'],scope=['block','Checks coverage, not applicability or correctness of classification.'])
 obj=dict(original_id=i,new_id=None,template='bands',disposition='retired_plain',plain_check_id='mixed_plain1.runs:bands',question_id=z['id'],same_question_first=prior,same_input_first=plain,same_pair_first=pair,why=why,
  change='Replaced solver instance with exact run comparison, distinguishing controls, typed endpoint and row deletions, local optimal cut set and byte diagnostics.',
  q_before=s['q'],q_after=s['q'],excellent_before=s['excellent'],excellent_after=s['excellent'],points=s['points'],gates={k:s[k] for k in ('verified','failed')},official_unchanged=s,
  defects=codes,reviewer='proofimp-z3-20261217-0935 (internal diagnostic)',angles=angles,evidence=dict(source=score.record(src),card=score.record(card)))
 C['manifest_attacks']+=ctrl.test_gate(obj,s,i,I[0] if i!=I[0] else I[-1]);return obj

for i,s in zip(I,quality,strict=True):
 q,e,src=source(i,s);card=review(i,q,e,s);obj=decision(i,q,e,s,card,src)
 sources.append(src);cards.append(card);manifest.append(obj)
C.update(dict(items=len(I),files=len(files),locations=len(locs),questions=len(seen),arrays=len(arrays),directed_pairs=len(pairs),typed_profiles=test.free.cache_info().currsize,retired=len(manifest)))
summary=dict(counts=C,distributions=D)
for name,x in [('summary.json',summary),('sources.jsonl',sources),('cards.jsonl',cards),('manifest.jsonl',manifest)]:
 b=(''.join(m.enc(v)+'\n' for v in x) if type(x)==list else json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
 if sys.argv[1]=='create':
  with open(name,'xb') as f:f.write(b)
 else:assert P(name).read_bytes()==b,name
print(sys.argv[1],m.enc(C))
