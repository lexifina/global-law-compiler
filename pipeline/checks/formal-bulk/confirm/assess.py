"""Independent draw, compared on frozen question receipts. Do not update detectors from this sample."""
import json,hashlib,sys
from pathlib import Path
from collections import Counter
home=Path(__file__).resolve().parent
sys.path.append(str(home.parent/'broad/blind'));import rate as r
read=lambda p:json.loads((home/p).read_bytes())
sha=lambda p:hashlib.sha256((home/p).read_bytes()).hexdigest()

def compare(core,upto):
 r.root=home
 yn,dig=r.labels();ks=read('keys.json');deck=read('deck.json');j=read('joins.json');n=len(ks)
 assert sorted(yn)==list(range(1,n+1)) and len(deck)==n and j['counts']['V3']==j['counts']['V2']==n
 orig={i[-1] for i in read('../broad/blind/keys.json')}
 assert len({i[-1] for i in ks})==n and all(i[0]==b['lang'] and not i[1] for i,b in zip(ks,deck))
 overlap={i for i,k in enumerate(ks,1) if k[-1] in orig}
 A={i:s for i,s in yn.items() if 'X' not in s and i not in overlap}
 by={t['type']:t for t in core['types']}
 names=['extra','literal','locus']+(['transit'] if upto==7 else [])
 layers=[read(n+'.json') for n in names];assert all(z['joined']==n and len(z['question'])==n for z in layers)
 C=core[names[-1]]['union']['classes'];assert C.keys()<=by.keys()
 Z={i:deck[i-1]['lang'] for i in A}
 Q={i:set(deck[i-1]['questions'])|set(j['questions'].get(str(i),[])) for i in A}
 def score(x,obs):return r.conf(A,obs,x)
 def state(gate='',omit=()):
  obs={}
  for i,qs in Q.items():
   f=obs[i]=set()
   for k in qs:
    if k in omit or k not in C:continue
    if gate:
     g=by[k]['lang_filter'];good=g['reader_and_machine_pass']+(g['machine_only_pass'] if gate=='machine' else [])
     if Z[i] not in good:continue
    f.add(C[k])
    if k=='fbwindow':f.add('T')
  return {x:score(x,obs) for x in r.types}
 def rates(d):return {x:y['recall'] for x,y in d.items()}
 curve={'V2-3':rates(state())}
 for v,l in enumerate(layers,4):
  for i in A:Q[i].update(l['question'][str(i)])
  curve['V2-'+str(v)]=rates(state())
 out=dict(frame=read('frame.json'),assignment=dig,read=n,repeats=len(overlap),eligible=len(A),positive_provisions=sum(bool(s) for s in A.values()),languages=Counter(Z.values()),fingerprints={p:sha(p) for p in ['deck.json','keys.json','joins.json']+[k+'.json' for k in names]},note='Fresh blind shuffled short-clause draw 28..740 with masking, policy filters and overlap exclusion. No update to detection rules. One reader per provision. Success = any corresponding submitted question in reader-positive provision, not matched occurrence or legal interpretation. Reader gate additionally requires language admission, not individual success. Confidence intervals naive, not clustered. fbwindow contributes T and R. Glossary-use question is not a definition check; time magnitude is not necessarily a deadline. Compare strict proxy.',submitted=state(),machine=state('machine'),reader=state('reader'),by_stage=curve)
 out['narrower_proxy']=dict(omit=['fbtick','fblexicon','fbwindow'],recall=rates(state(omit={'fbtick','fblexicon','fbwindow'})))
 for k,x in C.items():
  u=by[k];obs={i:{x} for i in A if k in Q[i]};v=score(x,obs);v['family']=x
  for gate,keys in [('machine',['machine_only_pass','reader_and_machine_pass']),('reader',['reader_and_machine_pass'])]:
   v[gate]=score(x,{i:t for i,t in obs.items() if any(Z[i] in u['lang_filter'][g] for g in keys)})['recall']
  u['fresh']=v
 return out
if __name__=='__main__':
 c=read('../bulk.json');v=compare(c,int(sys.argv[1]));print(v['read'],v['eligible'],v['positive_provisions'],v['by_stage']);print({x:d['recall'] for x,d in v['reader'].items()})
