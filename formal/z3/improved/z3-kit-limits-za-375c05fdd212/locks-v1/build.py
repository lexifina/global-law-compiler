"""proofimp-z3-20261217-2030"""
from pathlib import Path as P
import sys,json,gzip,io,itertools as it
from collections import Counter
sys.path.insert(0,'../../tools')
from locks_limits1 import H,wire,experiment,theory,run,hit,tied,fixes
assert __debug__ and sys.argv[1:] in (['check'],['build'])

def emit(name,data):
 if sys.argv[1]=='check': assert P(name).read_bytes()==data,name
 else:
  with P(name).open('xb') as f:f.write(data)

def raw(rows):return b''.join(wire(row)+b'\n' for row in rows)
def compressed(x):
 b=io.BytesIO()
 with gzip.GzipFile(fileobj=b,mode='wb',mtime=0) as f:f.write(wire(x)+b'\n')
 return b.getvalue()

def brute():
 # No interval difference code, intersection counts or SMT. Literal finite tables.
 n=0
 for l,h in [(-1,0),(-1,1),(1,4)]:
  vals=range(l-2,h+3); spans=list(it.combinations_with_replacement(vals,2))
  for drop in range(4):
   points=[x for x in vals if (drop&1 or x>=l) and (drop&2 or x<=h)]
   def sign(a,b,c,d):return tuple(int(a<=x<=b)-int(c<=x<=d) for x in points)
   rows=[(a+b,sign(*a,*b)) for a,b in it.product(spans,repeat=2)]
   for p,q in it.product(range(l,h+1),repeat=2):
    z=(p,p,q,q);base=sign(*z);observed=[0]*16
    for w,val in rows:
     if val==base:continue
     f=any(base)!=any(val);eq=w[0]==w[1] and w[2]==w[3]
     flags=2+int(f)+4*int(eq and f)+8*int(eq)
     k=sum(2**j for j in range(4) if w[j]==z[j]);m=k
     while True:
      observed[m]|=flags
      if not m:break
      m=(m-1)&k
    for m in range(16):
     f,t,s=experiment(l,h,p,q,drop,m)
     assert observed[m]==bool(f)+2*bool(t)+12*bool(s),(p,q,m,drop)
     n+=1
 return n

def minimal(cases):return [m for m in cases if not any(k!=m and k&m==k for k in cases)]

def audit(row,prev):
 l,h,p,a,q,b=row['args'];z=(p,p,q,q);assert p==a and b==q
 base=run(l,h,*z);assert hit(base)==row['hit']
 counts=Counter();tests=[];minima=[];outside=[]
 for drop in range(4):
  batch=[]
  for m in range(16):
   r=experiment(l,h,p,q,drop,m);f,t,s=r;batch.append(r)
   counts.update({'cells':1,'flip':int(bool(f)),'table':int(bool(t)),'tied':int(bool(s)),
    'flip_only_if_untied':int(bool(f and not s)),'table_only_if_untied':int(bool(t and not s)),
    'table_not_flip':int(bool(t and not f))})
   if drop:
    for k,name in enumerate(['flip','table','tied']):
     assert not tests[0][m][k] or r[k]
     if bool(r[k])!=bool(tests[0][m][k]):counts['guard_effect_'+name]+=1
    continue
   old=prev['tests'][str(m)];moved=old['changed_table'];obs=old['outcomes']
   assert set(obs)==({'0','1'} if f else {str(int(p!=q))}) and bool(t)==bool(moved)
   for label,w in [*obs.items(),('table',moved)]:
    if w is None:continue
    assert fixes(z,w,m);val=run(l,h,*w)
    if label=='table':assert val!=base
    else:assert int(label)==hit(val)
    counts['old_witness_slots']+=1
    if not tied(w):
     outside.append([m,label]);counts['old_untied_slots']+=1
     if s:counts['old_untied_despite_tied_mobility']+=1
  tests.append(batch)
  minima.append([minimal([i for i in range(16) if not batch[i][k]]) for k in range(3)])
  assert minima[-1][2]==[5,6,9,10]
 assert minima[0][:2]==[prev['minimal_hit_masks'],prev['minimal_table_masks']]
 return dict(tests=tests,minima=minima,untied_parent_slots=outside,counts=dict(counts))
def main():
 d=theory();assert d.data.encode()==P('release.smt2').read_bytes() and d.answers()==P('release.out').read_bytes()
 emit('cache.json',wire(d.db)+b'\n')
 ids=P('../ids').read_text().splitlines();assert len(set(ids))==len(ids)==391
 load=lambda name:[json.loads(line) for line in P('../'+name+'.jsonl').read_bytes().splitlines()]
 prev=json.load(gzip.open('../necessity.json.gz'));states={};summ=Counter();manifest=[]
 for i,m,p,v in zip(ids,load('manifest'),load('plain'),load('reviews'),strict=True):
  assert i==m['original_id']==p['id']==v['id']
  assert len(v['angles'])==5 and set(v['defects'])=={f'L{k:03d}' for k in range(1,20)}
  assert m['after_q']==m['before_q']==0 and m['status']=='retired' and m['new_id'] is None
  assert m['remaining']==['L014','L017'] and m['gates']['verified']==['L012']
  k=p['key'];assert k==m['plain_key']
  if k not in states:states[k]=dict(args=p['args'],**audit(p,prev[k]))
  r=states[k];assert p['args']==r['args'];summ.update(r['counts'])
  manifest.append(dict(m,angles=v['angles'],cycle=2,parent_row_sha=H(wire(m)),state_sha=H(wire(r)),
   change='Retain plain limits1 comparison. Check guard removal and tied endpoints separately; no new solver candidate.',
   mask_minima=r['minima'],old_untied_slots=len(r['untied_parent_slots']),
   why=m['why']+'; varying supplied marks is a software sensitivity test, not a legal search.'))
 assert set(states)==set(prev)
 emit('states.json.gz',compressed(states));emit('manifest.jsonl',raw(manifest))
 meta=dict(items=len(ids),states=len(states),parent_untied_ids=sum(bool(x['old_untied_slots']) for x in manifest),
  solver_checks=len(d.db),weighted=summ,program=experiment.cache_info()._asdict(),finite_cells=brute())
 print(wire(meta).decode());emit('counts.json',wire(meta)+b'\n')
if __name__=='__main__':main()
