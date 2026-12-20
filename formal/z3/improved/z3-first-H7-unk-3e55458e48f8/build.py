# proofimp-z3-20261217-1650
from base import *
from challenge import run,basis
from inverse import experiment
assert __debug__
group='z3-first-H7-unk-3e55458e48f8'
def generate():
 q,F,C,decks,controls=inputs();bands,points=decode(controls)
 a,b=json.load(open('queue.json'));assert ids==a and set(b)=={f'L{i:03}' for i in range(1,20)}
 assert len(set(repr(terms(r))for r in rows.values()))==len(ids)
 panel,counts=run(bands,points);plots=basis(bands,points);batch,orders=experiment(bands,points)
 assert Path('inverse.smt2').read_bytes()==batch.data.encode()
 out=Path('inverse.out').read_text().splitlines();assert out==[v['expect']for v in batch.db.values()]
 S=[];P=[];M=[];accept=[]
 for k in ids:
  r=rows[k];s=source(k,r,json.loads(r['evidence']),F[k]);p=attack(k,r,s,C[k],q[k],controls.get(k));m=review(k,s,q[k],p)
  assert set(m['diagnostic_only'])==set(b) and q[k]['verified']==['L012','unique']
  assert s['kind']=='branch control' and s['label']==r['claim'] and s['stem']=='H7' and s['deck']=='Z7'
  assert m['action']=='retire' and m['new_id']==None and m['before']==m['after']==q[k]
  S.append(s);P.append(p);M.append(m)
  accept.append('\t'.join([k,s['label'],m['action'],str(q[k]['q']),','.join(q[k]['remaining']),','.join(q[k]['failed']),p['words']]))
 edits=[x for p in P for x in p['analysis']['edits']];slots=[x for p in P for x in p['slots']]
 assert all(p['unit']['separation'] for p in P)
 stats=dict(group=group,run=job,n=len(ids),retired=len(M),excellent_before=0,excellent_after=0,mean_q_before=0,mean_q_after=0,checks=len(out),solver=collections.Counter(out),reviewers=counts,
    profiles=len(P),backgrounds=len(P),deletions=len(edits),more_inputs=sum(x['drop_adds']!=None for x in edits),
    negation_still_sat=sum(x['negated_sat']for x in edits),occurrences=len(slots),forced_at_witness=sum(x['kill']!=None for x in slots),
    failed_unit_probes_at_witness=sum(int(not x['down'])+int(not x['up']) for x in slots),
    unit_separations=sum(bool(p['unit']['separation']) for p in P),unit_status_flips=sum(p['unit']['sat_after']!=p['unit']['sat_before']for p in P),
    signed_points=len(controls),vectors=len(decks['H7']['rule']['all_vectors']),missed=decks['H7']['unprobed_vectors'])
 def lines(L):return ''.join(J(x)+'\n'for x in L).encode()
 D={k+'.jsonl':lines(L)for k,L in [('manifest',M),('sources',S),('evidence',P),('queries',[dict(key=k,**v)for k,v in batch.db.items()])]}
 D.update({k+'.json':lines([x]) for k,x in [('decks',decks),('reviewers',panel),('priorities',orders),('summary',stats)]})
 D['acceptance.tsv']=('id\tlabel\taction\tQ\tremaining\tfailed\tplain_replay\n'+'\n'.join(accept)+'\n').encode()
 D['basis.json']=lines([plots]);return D
if __name__=='__main__':
 D=generate();mode,=sys.argv[1:];assert mode in ('stage','check','test')
 if mode=='check':
  for k,v in D.items():assert Path(k).read_bytes()==v,k
  print('byte replay OK',len(D))
 if mode=='stage':
  assert home.name=='.h7-1650' and (home.parents[1]/'LOCKS'/(group+'.lock')).read_text().split()[0]==job
  assert all(not Path(k).exists()for k in D)
  for k,v in D.items():
   with Path(k).open('xb')as f:f.write(v)
 print(D['summary.json'].decode().strip())
