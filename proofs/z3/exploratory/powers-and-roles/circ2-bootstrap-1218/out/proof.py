# proof-id: pf-af6fa8c86673
import json, hashlib, z3 as z

def check(name, ok):
    print('PASS' if ok else 'FAIL',name)
    if not ok: raise SystemExit(1)
check('Z3 '+z.get_version_string(), z.get_version_string()=='4.13.3')
raw=open('sources.json','rb').read()
check('snapshot digest',hashlib.sha256(raw).hexdigest()=='05ff1972911a6a90836f5f01e7bc93d8cbf599017b4ccdf3ef43dc676a452063')
rows=json.loads(raw)
check('all %d held text hashes'%len(rows), all(hashlib.sha256(t.encode()).hexdigest()==h for k,t,h,*_ in rows))
text={k:t for k,t,*_ in rows}
for k,q in [ ('constitution#art:xxi/art:2','Nine members of the commission shall constitute a quorum. Nine or more affirmative votes shall be required for any official action.'),
 ('code/gov/8252.5#text','shall be filled by the commission within the 30 days after the vacancy occurs'),
 ('code/gov/8252#text','The six appointees must be approved by at least five affirmative votes'),
 ('constitution#art:v/art:5','Unless the law otherwise provides'),('code/gov/1772#text','no mode is provided by law')]:
    check(k+' quote', q in text[k])

def test(name,expected,*conditions):
    s=z.Solver(); s.add(*conditions); r=s.check()
    check(name+' : '+str(r),r==expected)
    if r==z.sat: print('  '+', '.join(f'{d}={s.model()[d]}' for d in sorted(s.model(),key=str)))
S,U=z.sat,z.unsat
n,p,y,b,d,m,e=z.Ints('incumbents present yes batch departures next external')
# Closed transitions or explicit counterfactual external appointments, losses after decision.
def step(q=9,v=9,external=0,selfvote=False):
    return z.And(n>=0,n<=14,p>=0,p<=n+(b if selfvote else 0),y>=0,y<=p,
                 b>=0,e==external,n+b+e<=14,d>=0,d<=n+b+e,m==n+b+e-d,
                 z.Implies(b>0,z.And(p>=q,y>=v)))
test('six effective departures',S,step(),n==14,b==0,d==6,m==8)
test('any fill below nine',U,step(),n<=8,b>0)
test('induction: exit closed region',U,step(),n<=8,m>=9)
test('all six in one motion',U,step(),n==8,b==6)
test('compelled attendance and unanimity; plentiful pool',U,step(),n==8,p==n,y==p,b>=1)
test('duty excused or optional; no fill',S,step(),n==8,b==0,d==0)
test('waive only quorum',U,step(q=0),n==8,b>0)
test('waive only vote minimum',U,step(v=0),n==8,b>0)
test('implied exception to both; unanimous',S,step(8,8),n==8,b==1,d==0)
test('count incoming voter toward BOTH',S,step(selfvote=True),n==8,b==1,d==0)
test('outside appointment or restored incumbent',S,step(external=1),n==8,b==0,d==0,m==9)
test('nine can complete roster',S,step(),n==9,b==5,d==0,m==14)
a,c,o=z.Ints('largest second other')
found=z.And(a>=2,a<=3,c>=2,c<=3,o>=1,o<=2,y==a+c+o,y>=5,n==8,b==6,d==0,p==8)
test('founders under ordinary rules',U,step(),found)
test('special selection rule alone',S,step(0,5),found,y==5)
test('extend selection by analogy to later eight',S,step(0,5),found,y==8)
maps=z.And(a>=3,c>=3,o>=3,a+c+o>=9)
test('map by survivors',U,maps,a<=3,c<=3,o<=2)
test('map vote after restoring other seat',S,maps,a<=3,c<=3,o<=3)
# Separate map path: failure without referendum, mandatory petition; assume order and approval.
fail,petition,order,approval,cert=z.Bools('failure petition order approval courtCertificate')
test('compliant map fallback with eight still serving',S,step(),n==8,d==0,m==8,
     fail,z.Implies(fail,petition),order,approval,z.Implies(z.And(order,approval),cert))
test('chapter amendment recommendation by survivors',U,maps,a<=3,c<=3,o<=2)
