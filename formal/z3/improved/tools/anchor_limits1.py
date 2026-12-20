"""proofimp-z3-20261217-2005
Lift the assumed shared side. Target = clipped set identity, not syntax or provenance.
"""
import runpy,json
from fiber_limits1 import difference,merge,wire
validate=runpy.run_path('../../../../../kit/formal/schema.py')['validate']
def pt(v):return ((v,v),)
def glue(x,y):return merge(pt(x)+pt(y))
def shape(z):
 for a,b in z:validate('limits',json.loads(wire(dict(mode='either',a=a,b=b))))
 assert z[0]!=z[1]
def baseline(x,y):return ((pt(x),pt(y)),(pt(x),pt(x))) # split, equal
def test(l,h,x,y,z):
 shape(z)
 def directed(pair):
  a,b=pair;return difference(l,h,a,b),difference(l,h,b,a)
 total=sum(b-a+1 for u,_ in z for a,b in difference(l,h,u,()))
 return (directed(z[0])==(pt(x),pt(y)),directed(z[1])==((),()),total==2,any(a<=x<=b for a,b in z[1][0]))

def challenge(l,h,x,y):
 # Only one of the four observations lost in each of the first four tests.
 s,e=baseline(x,y);o=pt(l-1);r=glue(x,l)
 return dict(split=((pt(x),pt(l)),e),equal=(s,(pt(x),pt(l))),mass=(s,(r,r)),
             anchor=(s,(pt(y),pt(y))),empty=(s,(o,o)),both=((r,glue(y,l)),(r,r)),
             swap=(e,s),move=(s,(pt(l),pt(l))),balanced=((r,glue(y,l)),(o,o)),
             clean=(s,e),duplicate=tuple(tuple(side+side for side in u) for u in (s,e)),
             padding=tuple(tuple(o+side for side in u) for u in (s,e)))

def extend(s,n,c):
 l,h=s['domain'];x,y=n['private'];k=n['split_index'];assert n['shared_index']==0 and l<x<h and l<y<h
 z=challenge(l,h,x,y);drop={}
 for j,name in enumerate(('split','equal','mass','anchor')):
  assert test(l,h,x,y,z[name])==tuple(i!=j for i in range(4));drop[name]=z[name]
 # Under singleton shape with no link: all n possible equal marks; forced ordered split.
 # Under union shape: witness every omitted probe (split omissions already in inverse).
 split,eq=baseline(x,y);count=0
 for u in range(l,h+1):
  v=(split,(pt(u),pt(u)));sig=test(l,h,x,y,v);assert sig==(True,True,True,u==x)
  if u!=x:
   r=glue(x,u);bad=(split,(r,r));assert test(l,h,x,y,bad)==(True,True,False,True)
   count+=1
 assert count==h-l and test(l,h,x,y,z['empty'])==(True,True,False,False)
 assert test(l,h,x,y,z['balanced'])==(True,True,True,False)
 c.update(equal_alternatives=count,equal_negative_uses=count,equal_positive_uses=1,drop_tests=len(drop))
 # Original worked points and historical flip are functions of the observed tables.
 assert s['twin']['x'] in (x,y)
 for u,t in s['worked']:assert t==(k==0 and u in (x,y))
 return dict(drops_split_first=drop,equal_singleton_alternatives=count,
   anchor_replay=f'Keep A alone at {x} and B alone at {y} on the unequal test. In the equal test move both marks from {x} to {y}. '
       f'This preserves even signed answers and all four sizes; now B is shared, not A. Check that equal A includes {x}. '
       f'Also check that A covers two ticks summed across tests: adding {l} to both equal inputs alone passes the first check.')
