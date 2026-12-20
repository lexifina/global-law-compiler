from align.branch import *
from pathlib import Path
P=Path
read=lambda name:json.loads(P('align/'+name+'.json').read_text())
rows,claims,first,back=map(read,['draw','draft','first','back'])
def measure(z):
 pa=z['packet']['pair'];g=pa['annotation']['groups']
 return (int(g[0][0]['as']),int(g[1][0]['as']),pa['annotation']['units'])

def evaluate():
 assert set(first)==set(claims)=={t['id'] for t in rows}
 assert set(back)=={k for k,v in claims.items() if v and isinstance(v,list)}
 rated,counts={},Counter();summary={}
 for t in rows:
  key=t['id'];ds=t['docs'];g='-'.join(d['lang'] for d in ds)
  f=first[key];me=claims[key];drafts=me if isinstance(me,list) else []
  yes=back.get(key,{}).get('faithful') is True
  known=Counter(tuple(x[:3]) for x in f['pairs']);given=Counter(measure(p) for p in drafts);valid=bool(f['safe'] and yes and given==known)
  if valid:assert len(given)==1 and len(drafts)==1
  state='unsure' if not f['safe'] else 'none' if not known else 'eligible'
  unit=Counter(all=1,opps=int(bool(known)),known=len(f['pairs']),drafted=int(bool(given)),complete=int(valid),false=int(back.get(key,{}).get('faithful') is False),**{state:1})
  counts.update(unit);summary.setdefault(g,Counter()).update(unit)
  rated[key]=dict(facts=f,state=state,back=back.get(key),proposal=[measure(p) for p in drafts],reason=me if isinstance(me,str) else None,agreed=valid)
 for k,v in summary.items():print(k,dict(v))
 print('Total',dict(counts))
 print('agreed',[k for k,v in rated.items() if v['agreed']]);return rated

def rollup(rated,runs):
 # Evaluable comparison only. No registration of translations as confirmed flags or detector votes.
 roll={}
 for t in rows:
  for d in t['docs']:
   key=(t['cc'],d['lang']);r=roll.setdefault(key,dict(source='method-theory',stage='scan',wave=5,method='formal',cc=t['cc'],level='constitution',lang=d['lang'],documents=1,provisions=0,flags=0,read=0,real=0));r['provisions']+=1
  if runs.get(t['id'],{}).get('answer')=='signal':r['flags']+=1
 assert sum(d['provisions'] for d in roll.values())==len(rows)*2
 return ''.join(json.dumps(x)+'\n' for x in roll.values())

def live(accept):
 rated=evaluate();runs={}
 for k in accept:
  assert rated[k]['agreed'];z=claims[k][0];pkt=z['packet'];who='independent h44 and h43'
  receipt=z['digest'];assert r.digest(r.draft('parallel',pkt)[1])==receipt
  indata=dict(pkt,review=dict(faithful=True,receipt=receipt,reader=who))
  d=r.line(json.dumps(indata).encode());runs[k]=d
  print(k,d.get('answer'),d.get('check_result'),d.get('method'),d.get('total_cpu'),d.get('error'))
 with P('align/ratings.json').open('x') as f:json.dump(dict(rated=rated,runs=runs),f)
 with P('align/coverage').open('x') as f:f.write(rollup(rated,runs))
if __name__=='__main__':evaluate()
