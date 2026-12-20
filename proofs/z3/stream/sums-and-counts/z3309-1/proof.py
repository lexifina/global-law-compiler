# proof-id: pf-766f1ebceb57
"""Run python proof.py CASE SEED [delete]. Exact premises in frozen prereg/CASE.md."""
import sys,z3 as z,json,hashlib,pathlib
case,seed=sys.argv[1:3]; delete=sys.argv[3:]==['delete']
assert z.get_version_string()=='4.15.4' and case in ['1','2']
f=pathlib.Path('prereg/'+case+'.md');h=hashlib.sha256(f.read_bytes()).hexdigest()
assert h=={'1':'ee7ec2993d57f31e8c834c26212731f0bacfd5e442ca7c171068290731ed920e','2':'1e27c8741230e1023def0d1ba68dd0988f909bba188e707672a76192af3902b3'}[case]
s=z.Solver();s.set(random_seed=int(seed))
def rule(label,*xs):s.assert_and_track(z.And(*xs),label)
if case=='1':
    # §1: “Twenty-seven”, “Twelve”, “Four”; “appointive and ex-officio members”
    n,a,b,c=z.Ints('appointed oneYear twoYears threeYears')
    rule('appointive_list',n==27+12+4)
    # §4: “shall serve for one year ... two years ... three years ... indicated in their appointments”
    rule('allocate',a+b+c==n,a>0,b>0,c>0)
    if not delete:
        # “one-third of the members appointed under this Act ... one-third ... and one-third”
        rule('thirds',3*a==n,3*b==n,3*c==n)
    else: s.add(a<=b,b<=c,c-a<=1) # stronger control: exhibit near-even distribution
else:
    n,k,a,b=z.Ints('members halfFloor firstRenewal nextRenewal')
    # Art 10: “En el evento en que el número de integrantes del Consejo sea impar”
    rule('odd',n==2*k+1,k>=1)
    # Art 340 “se renovará parcialmente”; art 10 “la mitad ... cada cuatro años”
    # allow the two nearest whole choices before enforcing the rounding direction
    rule('partial',a>0,b>0,a<n,b<n,k<=a,a<=k+1,k<=b,b<=k+1)
    # “período de ocho años”: appointments at the first ordinary renewal persist at +4.
    # Weak necessary capacity bound even if some seats renew in neither wave.
    rule('term_survival',a+b<=n)
    if not delete:
        # “aproximar el cociente al número entero siguiente”
        rule('round_up',a==k+1,b==k+1)
    else:s.add(n==33,a+b==n) # concrete odd test size; not an observed membership
r=s.check();print(json.dumps(dict(case=case,hash=h,seed=seed,delete=delete,result=str(r),detail=str(s.model() if r==z.sat else s.unsat_core()))))
assert r==(z.sat if delete else z.unsat)
