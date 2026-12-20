"""All-input projection audits; no source credit."""
from share_window1 import *
# Compare a symbolic instance to its direct rule on all satisfying pin assignments.
# Every input admits exactly one such assignment by substitution (all pins are x_i = a_i).
def project(db,name,f,args):
 sort='Int'; xs=['x']; vs=['a']; aux=['b']; subs=['a']; redundant=[]
 if f=='future':
  xs+=['y'];vs+=['b'];subs+=['b'];aux=[];gs=['(>= x y)'];direct='(not (< a b))'
 elif f=='equal':gs=['(= x b)'];direct='(= a b)'
 elif f=='sum':
  k=len(args[0]);xs=['x'+str(i) for i in range(k)];vs=['a'+str(i) for i in range(k)];subs=vs
  gs=['(= (+ '+' '.join(xs)+') b)'];direct='(= 0 (- b '+' '.join(reversed(vs))+'))'
 elif f=='replay':gs=['(>= x 1)','(<= x b)'];direct='(not (or (<= a 0) (< b a)))'
 else:
  assert f=='real';sort='Real';gs=[f'({args[1]} a x)',f'({args[2]} b x)'];direct='(< a b)' if args[1]=='<=' else '(< b a)';redundant=[0]
 eq=[f'(= {x} {a})' for x,a in zip(xs,subs,strict=True)]
 def conj(g):return '(and '+' '.join(g)+')' if g else 'true'
 tests=[('projection',[f'(xor {conj(gs)} {direct})'],'unsat'),('positive',gs,'sat'),('negative',[not_(conj(gs))],'sat')]
 for j in range(len(gs)):
  tests.append(('erase guard '+str(j),gs[:j]+gs[j+1:]+[not_(gs[j])],'unsat' if j in redundant else 'sat'))
 db.section(name,sort,xs+vs+aux,eq,tests)
 if f=='real':
  db.section(name,sort,xs+vs+aux,[],[('without pin only if',gs+[not_(direct)],'unsat')])
 return dict(symbolic_pins=eq,goal=gs,direct_sat=direct,redundant_guards=redundant)

def eval_case(f,args):
 # Pins, expanded guards on arbitrary assignments, and witnesses for each free pin & both polarities.
 if f=='real':
  a,op,_,b=args;a,b=F(a),F(b);s=1 if op=='<=' else -1
  return [a],lambda x:[s*(x[0]-a)>=0,s*(b-x[0])>0],[a],[b],[[a]]
 a,b=args
 if f=='future':return [a,b],lambda x:[x[1]<=x[0]],[0,0],[0,1],[[b,b],[a,a]]
 if f=='equal':return [a],lambda x:[x[0]==b],[b],[b+1],[[b]]
 if f=='replay':return [a],lambda x:[x[0]>=1,x[0]<=b],[1],[0],[[1]]
 assert f=='sum';good=a.copy();good[0]+=b-sum(a);bad=good.copy();bad[0]+=1
 return a,lambda x:[b-sum(x)==0],good,bad,[a[:j]+[v+b-sum(a)]+a[j+1:] for j,v in enumerate(a)]

def diagnose(f,args,e,sat):
 pinned,goal,good,bad,free=eval_case(f,args);g=goal(pinned)
 assert all(g)==sat and all(goal(good)) and not all(goal(bad))
 assert len(pinned)==len(free) and e['box']==e['erased']=='sat' and e['drops']==['sat']*(len(free)+1)
 for j,x in enumerate(free):assert x[:j]+x[j+1:]==pinned[:j]+pinned[j+1:] and all(goal(x))
 omit=[all(g[:i]+g[i+1:]) for i in range(len(g))]
 if f=="real":
  pinned,good,bad,free=[[str(t) for t in v] for v in (pinned,good,bad)]+[[[str(t) for t in v] for v in free]]
 return dict(background=pinned,opposite_with_pins='unsat' if sat else 'sat',erased_for=good,erased_against=bad,drop_each_pin=free,drop_combined_goal=pinned,individual_guards=g,sat_omit_guard=omit)
