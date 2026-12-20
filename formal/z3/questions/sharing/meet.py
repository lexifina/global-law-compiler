"""Conditional comparison on stipulated finite cells. No extraction, fallback or default readings."""
from datetime import date
import calendar,re,time,json
fields='country place actor action object trigger occasion unit testday'.split()
flags='eligible resident selected exempt restored displaces'.split()
FAIL='incomplete or outside profile'
def need(b):
 if not b:raise ValueError(FAIL)
def exact(d,ks):need(type(d)==dict and set(d)==set(ks))
def val(s):need(type(s)==str and re.fullmatch(r'[A-Za-z0-9_.:-]{1,80}',s))
def day(s):
 val(s);d=date.fromisoformat(s);need(d.isoformat()==s);return d
def daterange(x):
 need(type(x)==list and len(x)==2);l,r=map(day,x);need(l<=r)
def year(n):need(type(n)==int and 1600<=n<=2399)
def guard(t,env,depth=0):
 exact(t,['all','unless']);need(depth<8 and isinstance(t['all'],dict) and t['all'] and type(t['unless'])==list and len(t['unless'])<=4)
 for k,v in t['all'].items():need(k in flags and type(v)==bool)
 ok=all(env[k]==v for k,v in t['all'].items());xs=[guard(w,env,depth+1) for w in t['unless']]
 return ok and not any(xs)

def side(z,q):
 exact(z,'event version range clock threshold feb29 years guard'.split())
 e=z['event'];exact(e,fields)
 for f in fields:val(e[f]);need(e[f].lower() not in {'unknown','unspecified','open','na','none'})
 need(e['unit']=='completedYears');dt=day(e['testday']);val(z['version']);daterange(z['range']);clk=day(z['clock']);need(clk<=dt)
 need(type(z['threshold'])==int and 1<=z['threshold']<=120 and z['feb29'] in ['mar','feb']);xs=z['years'];need(type(xs)==list and len(xs)==2)
 for y in xs:year(y)
 need(xs[0]<=xs[1]);m,d=q['birthMD'];after=(m,d)>(clk.month,clk.day)
 if (m,d)==(2,29) and (clk.month,clk.day)==(2,28) and not calendar.isleap(clk.year):after=z['feb29']=='mar'
 lit=guard(z['guard'],q['facts']);live=z['range'][0]<=dt.isoformat()<=z['range'][1]
 return (tuple(e[f] for f in fields),xs[0],min(xs[1],clk.year-int(after)),clk.year,not after,z['threshold']),lit and live

def prepare(q):
 exact(q,['birthMD','facts','left','right','kind']);need(q['kind']=='stipulated:compare_inclusive_cutoffs');b=q['birthMD'];need(type(b)==list and len(b)==2 and all(type(v)==int for v in b));date(2000,*b)
 env=q['facts'];exact(env,flags);need(all(type(v)==bool for v in env.values()))
 (a,l),(b,r)=side(q['left'],q),side(q['right'],q)
 if not l or not r:return []
 a,b=(0,*a[1:]),(int(a[0]!=b[0]),*b[1:])
 if q['birthMD']!=[2,29]:return [(a,b)]
 # Map to disjoint nonempty possible birth-year cells so no false Feb 29 witness.
 return [((a[0],y,y,*a[3:]),(b[0],y,y,*b[3:])) for y in range(max(a[1],b[1]),min(a[2],b[2])+1) if calendar.isleap(y)]

def fast(blocks):
 feasible=False;cert=[];picks=[]
 for a,b in blocks:
  lo=max(a[1],b[1]);hi=min(a[2],b[2]);same=a[0]==b[0]
  feasible |= same and lo<=hi
  i,j=sorted(x[3]-x[5]-int(not x[4]) for x in [a,b]);y=max(lo,i+1)
  w=y if same and y<=min(hi,j) else None
  if w is not None:picks.append(w)
  cert.append((a,b,w))
 return min(picks,default=None),feasible,cert

def independent(q):
 # Different algorithm: build both tables over the stipulated actor's birth dates independently.
 # No ordinal cut arithmetic or use of prepared inputs.
 def populate(z):
  ev=z['event'];clk=date.fromisoformat(z['clock']);when=date.fromisoformat(ev['testday']);tab={}
  if when not in closed(z['range']):return tab
  tasks=[(z['guard'],False)];stack=[]
  while tasks:
   g,expanded=tasks.pop()
   if not expanded:tasks.extend([(g,True)]+[(c,False) for c in g['unless']]);continue
   excepted=[stack.pop() for _ in g['unless']];stack.append(g['all'].items()<=q['facts'].items() and True not in excepted)
  if stack!=[True]:return tab
  for t in range(z['years'][0],z['years'][1]+1):
   try:born=date(t,*q['birthMD'])
   except ValueError:continue
   if born>clk:continue
   n=z['threshold']
   try:birthday=born.replace(year=t+n)
   except ValueError:birthday=date(t+n,2,28) if z['feb29']=='feb' else date(t+n,3,1)
   tab[(tuple(sorted(ev.items())),born)]=birthday<=clk
  return tab
 def closed(days):
  class Segment:
   def __contains__(self,t):return (t-date.fromisoformat(days[0])).days>=0 and (t-date.fromisoformat(days[1])).days<=0
  return Segment()
 l=populate(q['left']);r=populate(q['right']);joint=l.keys()&r.keys();ys=[b.year for (e,b) in joint if l[e,b]!=r[e,b]]
 return min(ys,default=None),bool(joint)

def solve(q):
 try:bs=prepare(q)
 except (KeyError,TypeError,ValueError,IndexError):return dict(status='unknown',reason=FAIL)
 w,ok,cert=fast(bs)
 if independent(q)!=(w,ok):return dict(status='unknown',reason='check disagrees')
 return dict(status='not comparable' if not ok else 'conditional difference' if w is not None else 'equal here',first=w,cert=cert)
