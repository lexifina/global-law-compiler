"""Offline replay of a closed batch. No new admissions."""
import sys,subprocess,json,copy
from collections import Counter,defaultdict
from pathlib import Path as P
from hashlib import sha256
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
sys.path.insert(0,'../tools');sys.path.append('../../../../kit/formal')
import schema,replay,mixed_plain1 as m,bridge
assert __debug__
def sha(b):return sha256(b).hexdigest()
def digest(o):return sha(m.enc(o).encode())
def file(p):return sha(P(p).read_bytes())
ids=P('ids').read_text().splitlines();base='../../../';audit=base+'register/audit.parquet';lookup=base+'standard/lookup.py';qual=base+'quality.parquet'
assert file('ids')=='6f21e8257bd8052bf86b59048d24aba0244b4a2f5272dc43ce0340287c83eadc' and len(set(ids))==len(ids)==233
assert file(audit)=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541'
rows={a['id']:a for a in pq.read_table(audit,filters=[('id','in',ids)],use_threads=False).to_pylist()}
assert set(rows)==set(ids)
def validate(t,d,r):
 schema.validate(t,r)
 if t=='chain':
  a,h=d
  for l,b in sorted(e['when'] for e in r['entries']):
   if a!=l:raise ValueError
   a=b+1
  if a!=h+1:raise ValueError

def check(t,d,r):
 a=m.runs(t,d,r);v=replay.replay(t,r,d)[0];b=v['eligible' if t=='impossible' else 'hit'];assert a==tuple(map(tuple,b)),(t,d,r,a,b)
 return a

def clean(t,d,r):
 z=copy.deepcopy(r)
 if t=='power':
  for a in z['acts']:a['actor']=z['grants'][0]['actor']
 else:
  assert t=='bands';rows=z['rows'];rows.sort();assert rows[0][0]<=d[0] and rows[-1][1]>=d[-1]
  for a,b in zip(rows,rows[1:]):assert a[1]<b[0];a[1]=b[0]-1
 validate(t,d,z);assert not check(t,d,z);return z

def cuts(t,d,r):
 l,h=d
 if t=='clocks':
  u,v=(r[k] for k in 'ab');assert all(c['period']=='hour' and c['start']<=l for c in (u,v))
  return [c['start']+c['amount']+c['excluded_hours'] for c in (u,v)]+[0,0]
 rows=r['rows'];assert [u['answer'] for u in rows]==['within','over']*2
 ab=[];pq=[]
 for u,v in [rows[:2],rows[2:]]:
  j,x=u['when'];assert j==l and v['when']==[x+1,h] and u['rank']==v['rank'] and len(u['rank'])<=1
  ab.append(x);pq.append((u['rank'] or [0])[0])
 return ab+pq

def missing(d,r,params):
 l,h=d;a,b,p,q=params;assert p!=q and a==b
 c=a+1 if a+1<h else a-1;assert l<=c<h
 z=copy.deepcopy(r);z['rows'][2]['when'][1]=c;z['rows'][3]['when'][0]=c+1
 validate('outcomes',d,z);assert not check('outcomes',d,z) and not bridge.fast(l,h,a,c,p,q)
 extra=bridge.fast(l,h,a,c,0,0);assert extra
 return dict(second_cut=c,false_disagreement_without_rank=extra)

def explain(t,r,x):
 z=replay.point(t,r,x)
 if t=='bands':return 'Covered by '+str(sum(a<=x<=b for a,b in r['rows']))+' rows; exactly one is required.'
 if t=='chain':
  u=next(row['to'] for row in r['entries'] if row['when'][0]<=x<=row['when'][1]);path=[]
  while u in r['nodes'] and u not in path:path.append(u);u=r['nodes'][u]
  return ' -> '.join(path+[u])+('; a node repeats.' if u in path else '; terminal reached.')
 if t=='power':return 'An active proposal has no matching active grant.' if z['hit'] else 'All active proposals have matching grants.'
 if t=='circle':return 'Consistent starting values: '+str(0 if z['none'] else 2 if z['multiple'] else 1)+'.'
 if t=='outcomes':return 'Top answers: '+str(sorted({u['answer'] for j,u in enumerate(r['rows']) if z['win:'+str(j)]}))+'.'
 if t=='impossible':return 'Inside both conditions.' if z['eligible'] else 'Fails at least one condition.'
 label='On time' if t=='clocks' else 'Included'
 return label+' in A: '+str(z['branch:a'])+', B: '+str(z['branch:b'])+'.'
methods=dict(chain='Backward reachability in a fixed functional graph (unknown is not failure)',power='Subtract same-actor grant windows from active proposals',circle='Two-bit composition of identity, inversion and constants; count fixed points',countries='Intersection or uncovered part of closed unions',impossible='Maximum lower endpoint against minimum upper endpoint',outcomes='Intersect unlike equally ranked answers and remove higher coverage',clocks='Symmetric difference of inclusive windows',bands='Uncovered union plus pairwise intersections')
stats=defaultdict(Counter);scope_map=defaultdict(dict);manifest=[];sources=[];tests=[]
def clock_table(i,t,d,r,tr,q,Y,W,scope):
 if t not in ('outcomes','clocks') or q['unit']!='hour':return
 ps=[];probes=[]
 for u,y in [(r,Y),(tr,W)]:
  args=cuts(t,d,u);assert bridge.fast(*d,*args)==y;ps.append(args)
  a,b,p,k=args
  probes.append(missing(d,u,args) if p!=k and a==b else None)
 stats['bridge'][t]+=1;stats['priority_probe'][t]+=sum(bool(p) for p in probes)
 assert t not in scope_map[scope];scope_map[scope][t]=(i,ps)
 return dict(cut_rank=ps,rank_mutants=probes)

def item(i,S):
 a=rows[i];e=json.loads(a['evidence']);rec=e['record'];q=schema.verify(rec,'z3',i[4:]);schema.check(q)
 A=e['attack'];L=e['lift'];V=e['provenance'];t=q['template'];d=q['domain'];r=q['rules'];tr=q['twin']['rules'];x=q['twin']['x'];inv=t=='impossible'
 assert all('kit:'+f['receipt']==i for f in (A,L,V,rec)) and json.loads(a['statement'])==[d,r]
 assert S['id']==i and S['version']=='v3' and S['kind']=='z3' and S['diagnostic']=='plain' and not S['excellent'] and S['q']==0
 assert sorted(a['codes'].split())==sorted(S['original']) and 'L014' in S['remaining'] and 'search' in S['failed']
 stats['codes'].update(S['original']);stats['gates'].update(S['failed']);stats['sources'][V['src']+'/'+V['second']]+=1
 Y=check(t,d,r);W=check(t,d,tr);query='sat' if Y else 'unsat'
 assert L['ok'] and A['both']==L['fixed']==L['second']==query and S['query']==[query]
 assert L['box']=='sat' and L['erased']==['sat','sat'] and L['point_xor']=='unsat'
 assert (A['opposite']=='sat')==(Y!=(tuple(d),))
 assert (L['w'] is None and not Y) or (Y and m.at(L['w'],Y))
 assert V['global_same']==(bool(Y)==bool(W))==('L011' in S['original'])
 assert A['global_hit']==(bool(Y)^inv) and V['global_twin']==(bool(W)^inv)
 assert m.at(x,Y)!=m.at(x,W) and replay.point(t,r,x)['hit']!=replay.point(t,tr,x)['hit']
 controls=[[u['x'],u['hit']] for u in q['decided']]
 for j,on in controls:assert (m.at(j,Y)^inv)==on==replay.point(t,r,j)['hit']
 stats['controls'][t]+=len(controls);stats['templates'][t]+=1;stats['query'][query]+=1;stats['opposite'][A['opposite']]+=1;stats['prior_erased'][A['erased']]+=1
 # Query-positive/negative pair, not a claim about legal polarity.
 z=clean(t,d,r) if V['global_same'] else None
 pair={'base':(r,Y),'twin':(tr,W)}
 if z is not None:pair['extra']=(z,());stats['local_only'][t]+=1
 bad='base' if Y else 'twin';good='extra' if z else 'twin' if Y else 'base'
 index=pair[bad][1][0][0]
 assert d[0]<=index<=d[1] and not pair[good][1]
 def test_control(pos,neg):return m.at(index,pair[pos][1]) and not pair[neg][1]
 assert test_control(bad,good) and not test_control(good,bad)
 # Alternative, valid assignments after releasing all profile values.
 if t=='chain' and not Y:
  assert A['erased']=='unsat'
  for j,entry in enumerate(r['entries']):
   key='to'+str(j);assert L['drop'][key]=='sat'
   for node in r['nodes']:
    u=m.changed(r,['entries',j,'to'],node);validate(t,d,u);assert not check(t,d,u)
   u=m.changed(r,['entries',j,'to'],'dead')
   try:validate(t,d,u)
   except ValueError:stats['invalid_target_only'][key]+=1
   else:raise AssertionError
 releases=m.releases(t,d,r,validate,check);assert set(releases)==set(L['drop'])
 for k,v in releases.items():
  assert L['drop'][k] in ('sat','unsat') and (not Y or L['drop'][k]=='sat')
  stats['trials'][t]+=v['tested'];stats['effect'][v['effect']]+=1
  stats['drop'][query+'/'+L['drop'][k]+'/'+v['effect']]+=1
 scope=digest([q[k] for k in ('scope','doc','second','law','edition','domain','unit')])
 table=clock_table(i,t,d,r,tr,q,Y,W,scope)
 name='plain:'+digest([t,d,r]);proof=digest(e)
 sources.append(dict(original_id=i,record_hash=digest(rec),evidence_canonical=proof,scope_hash=scope,template=t,domain=d,rules=r,twin=tr,x=x,controls=controls,extra=z))
 def read(j):return {key:explain(t,u,j) for key,(u,_) in pair.items()}
 tests.append(dict(original_id=i,check_id=name,ranges={k:cells for k,(_,cells) in pair.items()},query_positive=bad,query_negative=good,first=index,first_replay=read(index),local=x,local_replay=read(x),table=table,releases=releases,historical=dict(drop=L['drop'],erased=L['erased'],earlier_erased=A['erased'],opposite=A['opposite'],w=L['w'],src=V['src'],second=V['second'])))
 why=methods[t]+'. Direct computation; no independent second reading.'
 if z:why+=' Supplied control changes a point but not existence.'
 manifest.append(dict(original_id=i,new_id=None,plain_check_id=name,template=t,disposition='retired_plain',why=why,change='Replace solver use with exact ranges, swapped controls and typed field trials.'+(' Added negative control.' if z else ''),q_before=S['q'],q_after=S['q'],excellent_before=S['excellent'],excellent_after=S['excellent'],gates=dict(verified=S['verified'],failed=S['failed']),points=S['points'],official_unchanged=S))

def pins():
 files=[audit,qual,base+'STANDARD.md']+[base+'standard/'+n+'.py' for n in ('lookup','score','q','q2','q3','review')]+['../tools/'+n+'.py' for n in ('limits1','impossible1','union_limits1','plain_circle_a1')]
 p={f:file(f) for f in files}
 assert p[qual]=='d21212ec8bc7ba5b617684a1b6e8804f7d7f741eed56f3b71610094b9d1df3e2'
 assert p[lookup]=='ac65c334047b311005c5aaac885335c2e414fda22e497ffffc126bd8ae45c635'
 assert p[base+'STANDARD.md']=='75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110'
 return dict(files=p,kit=schema.engine(),group=file('ids'))

def official():
 # Reapply the standard reducer to the frozen historical predicates. No new gate evidence.
 sys.path.insert(0,base+'standard');import score
 tiers=base+'register/tiers.parquet';assert file(tiers)==score.PIN['tiers.parquet']
 tier={a['id']:a for a in pq.read_table(tiers,filters=[('id','in',ids)],use_threads=False).to_pylist()}
 output=subprocess.check_output([sys.executable,'-B',lookup],input=P('ids').read_bytes());scores=list(map(json.loads,output.splitlines()));assert [s['id'] for s in scores]==ids
 for i,S in zip(ids,scores):
  v=rows[i];t=tier[i];c=t['remaining'];y=json.loads(v['evidence'])['lift'];assert not S['digits_only'] and S['receipt'] is None
  assert v['family']==t['family']==S['family'] and v['kind']=='Z3'
  ok={'unique':t['group'] in {'solver','single_law','general'} and 'L009' not in c and v['grade']!='archive','L012':y['box']=='sat' and y['passed'] and y['ok'] and 'L012' not in c}
  strength={'plain':'plain','solver':'unverified'}[t['group']]
  assessed=score.row(i,'z3',v['family'],c,t['original'],strength,ok,'audit.parquet',score.record([v,t]))
  # The published evidence hash adds route records, not inputs to score.row.
  assert all(S[k]==x for k,x in assessed.items() if k!='evidence')
  item(i,S)
 return score.PIN['tiers.parquet']

def pairs():
 pairs=[]
 for s,group in sorted(scope_map.items()):
  if len(group)!=2:continue
  i,a=group['clocks'];j,b=group['outcomes'];assert a==b
  pairs.append(dict(context_hash=s,clocks=i,outcomes=j,args=a))
 assert len(pairs)==30 and len(scope_map)==54
 return pairs

def finish():
 assert sys.argv[1:] in ([],['--create']);p=pins();smt=bridge.verify();tiers=official();paired=pairs()
 assert all([z['original_id'] for z in data]==ids for data in (manifest,sources,tests))
 unique=len({z['plain_check_id'] for z in manifest});assert unique==67
 assert sum(stats['effect'].values())==1920 and sum(stats['trials'].values())==4595
 assert stats['query']=={'sat':134,'unsat':99} and stats['local_only']=={'bands':4,'power':10}
 assert stats['invalid_target_only']=={'to0':12,'to1':12} and stats['priority_probe']['outcomes']==12
 assert p==pins()
 summary=dict(items=len(ids),retired=len(ids),excellent_before=0,excellent_after=0,mean_q_before=0,mean_q_after=0,new_ids=0,distinct_base_program_inputs=unique,paired=len(paired),methods=methods,stats=stats,cache=m.cached.cache_info()._asdict(),pins=p,tiers_sha256=tiers,generic_software_only=smt)
 def emit(name,b):
  if sys.argv[1:]:
   with open(name,'xb') as f:f.write(b)
  else:assert P(name).read_bytes()==b,name
 for name,data in [('sources',sources),('challenges',tests),('manifest',manifest),('matched',paired)]:emit(name+'.jsonl',(''.join(m.enc(x)+'\n' for x in data)).encode())
 emit('summary.json',(json.dumps(summary,sort_keys=True,indent=2)+'\n').encode())
 print('233/233 direct reductions, historical controls, valid field trials, v3 row and lookup agreed. 30 pairs. 0 counted.',summary['cache'])
if __name__=='__main__':finish()
