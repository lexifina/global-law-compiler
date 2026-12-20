"""Triage print positions, not legal equivalence. Run after certificate verification."""
from live import *
from functools import lru_cache
from itertools import combinations
from certify import term

def lcs(a,b):
 # all maximum cardinality monotone exact matches; edits insert/delete, no substitutions
 @lru_cache(None)
 def go(i,j):
  if not i*j:return {()}
  c=go(i-1,j)|go(i,j-1)
  if a[i-1]==b[j-1]:c=c|{t+((i-1,j-1),)for t in go(i-1,j-1)}
  m=max(map(len,c));return {u for u in c if len(u)==m}
 return [[list(p) for p in u] for u in sorted(go(len(a),len(b)))]

def evidence(a,b,tags):
 # Positive and negative results determine which witness or certificate to require.
 def act(tag):return tag in tags
 q={}
 if act('absent'):q['review_lead']=b[0]
 else:q['lead_links']=[i for i,x in enumerate(a)if x==b[0]]
 if act('omitted'):q['right_only']=[j for j,x in enumerate(b)if x not in a]
 if act('lists'):q['left_only']=[i for i,x in enumerate(a)if x not in b]
 if act('omission'):q['extra']=[j for j in range(len(b))if b[:j]+b[j+1:]==a]
 if act('duplicate'):
  q['homonyms']=[[i for i,x in enumerate(a)if x==n] for n,c in sorted(Counter(a).items())if c>1]
 def edges(test):return [i for i,(x,y) in enumerate(zip(a,a[1:]))if test(x,y)]
 if act('doubled'):q['tied_boundary']=edges(lambda x,y:x==y)
 if act('jump'):q['gap_boundary']=[[i,a[i]+1,a[i+1]-1]for i in edges(lambda x,y:y>x+1)]
 if act('adjacent'):q['restart_boundary']=edges(lambda x,y:x>y)
 # Partition A into maximal unit-rise runs for context attribution.
 cuts=sorted(q.get('restart_boundary',[])+q.get('tied_boundary',[])+[e[0]for e in q.get('gap_boundary',[])])
 q['runs']=[[i+1,j+1]for i,j in zip([-1]+cuts,cuts+[len(a)-1])]
 if act('omission'):
  q['align']=[[[i,k]for i,k in enumerate(j for j in range(len(b))if j!=s)]for s in reversed(q['extra'])]
 else:q['align']=lcs(a,b)
 return q

def decide(a,b,q,d):
 y=len(q['align'][0]);r=dict(unpaired=[len(a)-y,len(b)-y],ambiguous=len(q['align'])>1)
 if 'review_lead'in q:issue='new lead'
 elif 'extra'in q:issue='right insertion'
 elif 'right_only'in q:issue='right novelty'
 elif q.get('left_only'):issue='left novelty'
 elif Counter(a)!=Counter(b):issue='multiplicity'
 elif a!=b:issue='order'
 else:issue='same'
 r['issue']=issue
 if d is None:r['action']='stream only';return r
 i,j=[s['index']for s in d['sides']];r['slot']=[i,j]
 r['run']=next(t for t in q['runs'] if t[0]<=i<t[1]);r['repeated_left']=any(i in z for z in q.get('homonyms',[]))
 # bracket = complete locations and whether unpaired in any solution
 r['left_to']=sorted({dict(u).get(i,-1)for u in q['align']})
 r['right_to']=sorted({dict((y,x)for x,y in u).get(j,-1)for u in q['align']})
 if a[i]!=b[j]:
  r['action']='shift possible' if max(r['left_to']+r['right_to'])>=0 else 'both unpaired'
 elif j not in r['left_to']:r['action']='equal unsupported'
 elif len(r['left_to'])>1:r['action']='equal ambiguous'
 elif a!=b:r['action']='equal local only'
 else:r['action']='whole integers equal'
 return r

def triage():
 need(H(Path('consumer.sha').read_bytes())=='657f16c7cb7eda7966d40f2ddcd7fa6d37927ad2e2d95a6b02627de6ebf9f695','consumer')
 g={d['id']:d for d in load('digits.gz','02a6262ec22fcc1a4b3d3235838a88ce469c12467477cbc3f8b198ab5ea000e7')}
 p={d['id']:d for d in data('pairs.gz')};r=data('review.gz');need(r==list(route(data('live.gz'))),'routes')
 proofs={}
 for d in data('applied.gz'):
  tag=d['theorem'].removeprefix('Juris.').removesuffix('_spec');k=TAGS.index(tag)
  for v in d['pairs']:
   a,b=p[v]['a'],p[v]['b'];need(term(k,a,b)==(d['args'],d['call'],d['spec']),'pair binding')
   z=proofs.setdefault(v,{});need(tag not in z,'double');z[tag]=d
 work=[];tasks=[];allq={}
 for v,m in p.items():
  d=proofs[v];tags=[t for t in TAGS if d[t]['answer']=='true'];a,b=m['a'],m['b'];q=evidence(a,b,tags)
  work.append(dict(call=v,applied={t:d[t]['key']for t in TAGS},findings=q));allq[v]=q
 for row in r:
  i=row['receipt'];v=row['call'];g0=g.get(i);m=p[v];a,b=m['a'],m['b']
  need(row['tags']==[t for t in TAGS if proofs[v][t]['answer']=='true'],'labels')
  tasks.append(dict(receipt=i,call=v,**decide(a,b,allq[v],g0)))
 return work,tasks
if __name__=='__main__':
 w,t=triage();replay('witnesses.gz',w);replay('decisions.gz',t)
 print(len(w),len(t),Counter((x['issue'],x['action'])for x in t))
