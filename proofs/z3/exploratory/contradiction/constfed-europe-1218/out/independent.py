# proof-id: pf-26adae302d3c
from itertools import product
from sys import exit
# Independent enumeration by disposition, with expected counterexamples specified as bit strings.
def cases(n,judge,expected,label):
    delta=[]
    for row in product((0,1),repeat=n):
        if judge(*row): delta.append(''.join(map(str,row)))
    ok=delta==expected
    print(('PASS' if ok else 'FAIL'),label,2**n,'rows; conflicts:',','.join(delta))
    if not ok: exit(1)

def hospitals(valid,protected,carveout):
    if valid: return False
    # invalidity requires refusal. Can the claimant still get it?
    if carveout: return False
    return protected

def rally(g,y,h,special,material):
    if not material: return False # neither approves
    if any([g,y,h]): return False # ordinary permission on both sides
    return special

def removal(foreign,conviction,severe,public):
    if not all([foreign,conviction]): return False
    if public: return False
    return severe

def rights(local,suitable,eu,link):
    if local or not suitable: return False
    return all([eu,link])
cases(3,hospitals,['010'],'BE')
cases(5,rally,['00011'],'DE speech')
cases(4,removal,['1110'],'CH')
cases(4,rights,['0111'],'DE company')

def vote(breach,changed,possible):
    if changed and not possible: return False # incoherent
    if not breach or changed: return False
    return possible
cases(3,vote,['101'],'AT (incl. two incoherent rows skipped)')
# Independent disposition intersection, with a nearby control for each core reading.
def clash(direct,same,loss):
    choices={'waive','order'}
    if all((direct,same,loss)): choices.remove('waive')
    return not choices.intersection({'waive'})
cases(3,clash,['111'],'CH no common disposition')
for label,f,w,t in [('BE exception',hospitals,'010','011'),('DE honour',rally,'00011','00111'),
 ('CH public interest',removal,'1110','1111'),('DE connection',rights,'0111','0110'),
 ('AT actual change',vote,'101','111')]:
    good=f(*map(int,w)) and not f(*map(int,t))
    print('PASS' if good else 'FAIL',label,w,'->',t)
    if not good: exit(1)
# Independent arithmetic: reconstruct the exposed totals district by district.
rows = [(5208,8341,265),(4201,3193,204),(1305,2138,55),(1955,2258,119),
        (2217,2637,103),(3757,6119,266),(686,890,51),(1457,1375,89),
        (2312,3626,247),(7596,7903,402),(3785,2831,178)]
a,b,i=map(sum,zip(*rows))
margin=2251517-2220654
wins=[k for k in range(b+1) if margin-2*k<0]
if (a,b,i,margin,min(wins),2*b+i-margin)!=(34479,41311,1979,30863,15432,53738):
    raise SystemExit('FAIL election table')
print('PASS election table 11 districts; first reversal 15432; extreme lead 53738')
