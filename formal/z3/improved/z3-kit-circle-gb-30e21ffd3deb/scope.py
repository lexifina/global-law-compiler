"""audit of register projections only. No external texts."""
from pathlib import Path as P
import io,json,hashlib,re,sys,subprocess,collections,itertools
import pyarrow as pa,pyarrow.parquet as pq
assert __debug__
pa.set_cpu_count(1);pa.set_io_thread_count(1)
def load(n):return json.loads(P(n).read_bytes())
def enc(a):return json.dumps(a,separators=(',',':'),sort_keys=True)
def H(b):return hashlib.sha256(b).hexdigest()
ids=load('group.json')['ids'];src=load('sources.json');mrows=list(map(json.loads,P('manifest.jsonl').read_bytes().splitlines()))
live=subprocess.check_output([sys.executable,'-B','../../../standard/lookup.py'],input=('\n'.join(ids)+'\n').encode())
b=P('../../../register/audit.parquet').read_bytes();assert H(b)==src['files']['register/audit']
audit={a['id']:a for a in pq.read_table(pa.BufferReader(b),filters=[('id','in',ids)],use_threads=False).to_pylist()}
assert set(ids)==set(audit) and len(ids)==138
ring=load('ring.json');plan=load('plan.json');out={};C=collections.Counter;summary=C();by=C();tables=collections.defaultdict(list)
for m in mrows:tables[enc(m['fixed_points'])].append(m['original_id'])
for i,s,m,q in zip(ids,src['rows'],mrows,map(json.loads,live.splitlines()),strict=True):
 assert i==s['id']==q['id']==m['original_id'] and q==s['quality']
 assert q['version']=='v3' and not q['excellent'] and not q['q'] and q['remaining']==['L014']
 assert m['before']==m['after']=={k:q[k] for k in ['version','points','verified','failed','q','excellent','evidence','remaining']}
 assert m['original_codes']==q['original'] and m['action']=='retire' and m['new_id'] is None
 a=audit[i];assert H(enc(a).encode())==s['record_sha256']==m['source']
 e=json.loads(a['evidence']);u=e['record']['question'];d=u['doc'];t=u['scope'];v=m['variants'];r=m['global_results']
 assert u['second'] is None and d['cc']=='gb' and u['unit']=='scenario' and u['template']=='circle'
 assert re.fullmatch(r'[0-9a-f]{64}',d['sha']) and s['provenance'][1]=='single'
 assert (s['provenance'][0]=='unlocated')==('L018' in q['original'])
 assert m['country']=='gb' and [u['domain'],u['rules']]==s['statement'] and u['twin']==s['twin']
 assert m['background']=={'x':0,'rule_values':v['original']}
 hit=r['original']=='sat';p=m['fixed_points'];assert p==[[0],([0,1] if hit else [1])]
 assert ring['rows'][i]['keys']==[v['original'],v['suppliedTwin']]
 assert r['original']!=r['suppliedTwin'] and r['clean']=='unsat' and r['plant']=='sat'
 reused=sorted([v['original'],v['suppliedTwin']])==sorted([v['clean'],v['plant']]);summary['pair_reuse']+=reused
 scope=dict(doc=d['sha'],category=d['part']); mt=re.match(r'At character (\d+), (child|article) (\d+) cites (\d+)\.',t)
 if mt:
  pos,role,x,y=mt.groups();scope.update(offset=int(pos),role=role,child=x,cites=y)
  summary['number_equality_false_positive']+=x==y and not hit
  summary['number_equality_false_negative']+=x!=y and hit
  summary['number_equality_correct']+=int((x==y)==hit)
  by[role]+=1
 else:
  assert t.startswith(('Assume each','Section '))
  scope['role']='pair assumption' if t.startswith('Assume each') else 'exception assumption';by[scope['role']]+=1
 assert bool(mt)==reused
 peer=next(j for j in tables[enc(p)] if j!=i)
 calls=['hypothesis on two scenarios only','guard coverage decides','single producer; unadmitted controls',
 'packed inputs exclude labels','x=0 encodable, no law witness','resets supply uniqueness where present','no tested source definition',
 'producer slots only',dict(other_table_peer=peer,formula=m['check_id']),'no admitted consumer',
 dict(twin='flip',pair_reused=reused,changed=ring['rows'][i]['changed_scenarios']),
 'consistent encoded background','SAT no core' if hit else 'UNSAT depends on both guards, paired frees change result',
 'single reading','no independent ground facts',dict(individual_slot_drops_unchanged=len(m['free'])-2),
 'plain not literal pair',s['provenance'],'erased both directions possible']
 assert len(calls)==19 and all(val==r['original'] for field,val in m['free'].items() if field not in ('lower','upper'))
 assert hit or set(m['paired'].values())=={'sat'}
 out[i]=dict(scope=scope,scope_digest=H(t.encode()),rule=v['original'],review={f'L{j:03d}':a for j,a in enumerate(calls,1)})
# Number and position collisions. Predictions computed over program tables, not legal meaning.
local={i:a['scope'] for i,a in out.items() if 'offset' in a['scope']}
def test(fields):
 bins=collections.defaultdict(list)
 for i,scope in local.items():bins[tuple(scope[x] for x in fields)].append(i)
 mixed=[];pairs=0;loss=0
 for li in bins.values():
  votes=C(out[i]['rule'] for i in li); assert len(votes)<=2
  if len(votes)>1:
   mixed.append(li);loss+=min(votes.values())
   pairs+=sum(out[i]['rule']!=out[j]['rule'] for i,j in itertools.combinations(li,2))
 return dict(keys=len(bins),mixed=mixed,min_mistakes=loss,opposite_pairs=pairs)
checks={'+'.join(fs):test(fs) for fs in [('doc',),('doc','role','child','cites'),('doc','offset'),('doc','role','child','cites','offset')]}
assert len(checks['doc+role+child+cites']['mixed'])==1 and not checks['doc+offset']['mixed']
print(enc(dict(rows=out,summary=summary,roles=by,keys=checks,official_lookup_sha256=H(live))))
