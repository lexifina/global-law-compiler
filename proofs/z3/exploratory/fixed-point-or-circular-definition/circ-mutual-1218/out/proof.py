# proof-id: pf-b4d53f926f5d
import z3 as z
print('Z3', z.get_version_string())
B,F,H,Y,D,P = z.Reals('B F H Y D P')
a,b = z.Bools('a b') # receives a pension increased by rent
base = [B>0,F>0,H>=0,Y>H,D==(Y-H)/2,P>=0]
mid = [D>=B+F/2,D<B+F]
exact = [Y==H+2*B+F]
def check(label,conditions,expected=z.unsat):
    s=z.Solver(); s.add(*(base+conditions)); r=s.check()
    print(label, r)
    if r!=expected: raise RuntimeError(label)
def pos(x): return z.If(x>0,x,0)
def rate(other): return pos(B+z.If(other,F/2,F)-D)
def tag(other,reserve=0):
    r=rate(other)
    return z.And(r>0,r>pos(B-D),r>reserve)
def law(x,y,p=0): return z.And(x==tag(y,p),y==tag(x,p))
check('exact witness exists',exact+[law(a,b)],z.sat)
check('exact outside band',exact+[z.Not(z.And(*mid))])
for x,y in [(True,False),(False,True)]:
    check(f'counterexample to {x,y}',mid+[z.Not(law(x,y))])
check('any symmetric answer',mid+[law(a,b),a==b])
check('wrong exact amount',exact+[law(a,b),z.Or(rate(b)!=z.If(a,F/2,0),rate(a)!=z.If(b,F/2,0))])
check('below band not both', [D<B+F/2,law(a,b),z.Not(z.And(a,b))])
check('at/above upper not neither',[D>=B+F,law(a,b),z.Or(a,b)])
check('protect less than surplus changes solutions',mid+[P<B+F-D,law(a,b,P)!=law(a,b)])
check('protect entire surplus: other than neither tagged',mid+[P>=B+F-D,law(a,b,P)!=z.And(z.Not(a),z.Not(b))])
# Rival selectors or replaced inputs
for name,x,y in [('both use prior nonreceipt',False,False),('both count eligibility or deemed status',True,True),('A first frozen',True,False),('B first frozen',False,True)]:
    check(name+' inconsistent with simultaneous tags',mid+[z.Not(law(x,y))], z.sat if x==y else z.unsat)
check('sole claimant fails',mid+[z.Not(tag(False))])
check('combined calculated rate differs from full surplus',mid+[law(a,b),rate(b)+rate(a)!=B+F-D])
r,t=z.Reals('pooled_rent threshold')
check('half expenses not saturated despite high rent', [t>=0,r/2>=t+2*F/26,z.Or(3*(r/2-t)/4<F/26,3*(r/2-t)/8<F/52)])
# Replace simultaneous inputs by a common externally fixed status.
for prior in [False,True]:
    check('fixed input '+str(prior)+' fails to reverse both',mid+[
        a==tag(prior), b==tag(prior), z.Or(a==prior,b==prior)])
# Sequential decision with no prior receipt: freeze the first result.
for first,second in [(a,b),(b,a)]:
    check('ordered first '+str(first)+' fails to select first',mid+[
        first==tag(False),second==tag(first),z.Not(z.And(first,z.Not(second),law(a,b)))])
# Renaming claimants cannot change the total or create equal positive rights.
check('equal awards',mid+[law(a,b),rate(a)==rate(b)])
