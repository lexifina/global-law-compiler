"""Numerical diagnostics, not a source reader.
Free ALL three marks, keeping shape, which mark is shared, the box, observed
anchor outcomes on both sides and which side is empty. Count completions and
find the least additional point probes to determine both intersections.
"""
import json,gzip,sys,collections
from pathlib import Path
assert __debug__

def region(l,h,x,y,point,first):
 # canonical marks (a,b) for [a,b] or {a} subject to a<=b. 'first' means
 # shared a. Empty side has either b'<a or a'>b. Its anchors fail automatically.
 assert l<=x<=h and l<=y<=h and x!=y
 A=max(l+first,y+1 if y<x and not point else l)
 B=min(h-(not first),y-1 if y>x and not point else h)
 assert A<=x<=B
 # All live lower marks in [A,x] (point forces x), upper in [x,B].
 A=x if point else A
 left,right=x-A+1,B-x+1
 # For each shared mark, count all possible dead-side marks by arithmetic series.
 if first: ways=right*(A+x-2*l)*left//2
 else: ways=left*(2*h-x-B)*right//2
 return (A,x if point else B),ways,1 if point else left*right

def probes(x,s,e,A,B):
 # To force a left endpoint s, retain s if it might move right, and
 # exclude s-1 if it might move left. Symmetric at e. Each requirement
 # has an alternative differing in exactly that one tick, proving necessity.
 assert A<=s<=x<=e<=B
 if s<x:yield s,(s+1,e)
 if A<s:yield s-1,(s-1,e)
 if e>x:yield e,(s,e-1)
 if B>e:yield e+1,(s,e+1)

def pair(l,h,mode,a,b):
 if mode=='point':return [[a,a],[l,b]]
 t=[[a,h],[l,b]]
 if mode=='reverse':return t[::-1]
 assert mode=='forward';return t

def marks(l,h,mode,rows):
 r,t=rows[::-1] if mode=='reverse' else rows
 a,b=r[0],t[1];assert l<=a<=h and l<=b<=h and rows==pair(l,h,mode,a,b)
 return a,b

def live(rows,p):return all(a<=p<=b for a,b in rows)

def review(r,z,d):
 assert r['id']==z['id']==d['id']
 mode=z['mode'];point=mode=='point';l,h=r['domain']
 good,bad=[k['rules']['rows'] for k in (r,r['twin'])]
 if d['signal']:good,bad=bad,good
 a,b=marks(l,h,mode,good);c,f=marks(l,h,mode,bad)
 assert a<=b and c>f and (a==c)!=(b==f)
 first=a==c;s,e=a,a if point else b
 x,y=sorted(z['anchors'],key=lambda p:not live(good,p))
 assert live(good,x) and not live(good,y) and not any(live(bad,p) for p in (x,y))
 (A,B),n,k=region(l,h,x,y,point,first)
 # single-axis alternatives are a disjoint subset of this joint space
 single=sum(v['n'] for axis in z['axes'] for label,v in axis['classes'].items() if label not in ('caught','control'))
 assert n>=1+single and n>=k
 cert=[];lower,upper=A,B;incl=[x]
 for tick,(u,v) in probes(x,s,e,A,B):
  assert not point and l<=tick<=h and tick not in (x,y)
  if first:neg=[u,l]
  else:neg=[h,v]
  pos=[u,v];alt=pair(l,h,mode,*pos);other=pair(l,h,mode,*neg)
  assert neg[0]>neg[1] and u<=x<=v and not u<=y<=v
  assert live(alt,tick)!=live(good,tick) and abs(u-s)+abs(v-e)==1
  if live(good,tick):incl.append(tick)
  elif tick<x:lower=max(lower,tick+1)
  else:upper=min(upper,tick-1)
  cert.append(dict(tick=tick,expect_live=live(good,tick),omit_live_rows=alt,omit_empty_rows=other,
   reason=f'Omit {tick} and [{u},{v}] gives the same other labels as [{s},{e}], differing only at {tick}.'))
 assert lower==min(incl)==s and upper==max(incl)==e
 assert len({t['tick'] for t in cert})==len(cert)
 # Number of mark assignments after even a full point truth table.
 residual=(x-l)*(h-x+1) if point and first else ((h-x)*(h-x+1)//2 if point else (s-l if first else h-e))
 assert 1<=residual<=n and (residual==n)==(k==1)
 return dict(id=r['id'],live_side='twin' if d['signal'] else 'original',mode=mode,canonical_shared='a' if first else 'b',
  accepts=x,rejects=y,possible_extrema=[A,B],assignments=n,distinct_supports=k,after_full_table=residual,
  extra=cert,minimum=len(cert),single_axis_alternatives=single)

def main(stage):
 rows=json.load(gzip.open('sources.json.gz'))['rows'];read=lambda name: map(json.loads,open(name+'.jsonl'))
 out=[review(*triple) for triple in zip(rows,read('axis'),read('plain'),strict=True)]
 assert [x['id'] for x in out]==json.load(open('batch.json'))['ids']
 C=collections.Counter()
 for d in out:
  C['extra_'+str(d['minimum'])]+=1;C['extra_total']+=d['minimum'];C['alternate_marks']+=d['assignments']>1
  C['joint_only_ambiguity']+=d['assignments']>1 and d['single_axis_alternatives']==0
  C['alternative_support']+=d['distinct_supports']>1;C['full_table_ambiguous']+=d['after_full_table']>1
  C['assignments']+=d['assignments'];C['supports']+=d['distinct_supports']
 for name,data in [('joint.jsonl',out),('joint-counts.json',[C])]:
  raw=''.join(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n' for x in data).encode()
  if stage:
   with open(name,'xb') as f:f.write(raw)
  else:assert Path(name).read_bytes()==raw
 print('joint',dict(C))
if __name__=='__main__':
 assert sys.argv[1:] in (['stage'],['check']);main(sys.argv[1]=='stage')
