from build import *
import copy
from fractions import Fraction as Q
assert __debug__

def reject(name,fn):
 try:fn()
 except (AssertionError,ValueError,dr.Reject):return
 raise AssertionError('accepted '+name)

# Strictly ordered values above the largest root require two representatives.
D={'old':'Int','new':'Int'};A=[('>','old',Q(0)),('>','new','old')]
assert profile_status(A,D) and not any(x>0 and y>x for x in (-1,0,1)for y in (-1,0,1))
assert not profile_status(A+[('<=','new',Q(1))],D)
reject('affine cross term',lambda:fp.profile([('<',('*',Q(2),'new'),'old')],D))
reject('changed period',lambda:fp.profile([('=',('mod','c',Q(3)),Q(0))],{'c':'Int'}))
assert profile_status([('>','n',Q(1)),('<','n',Q(2))],{'n':'Real'})
assert not profile_status([('>','n',Q(1)),('<','n',Q(2))],{'n':'Int'})
for lb in (-103,-100,-99,-1,0,1,93,101,2500000):
 for width in (0,1,5,99,100,105):
  G=[('>=','c',Q(lb)),('<=','c',Q(lb+width)),('=',('mod','c',Q(100)),Q(0))]
  masks,_=fp.profile(G,{'c':'Int'})
  want={int(c>=lb)+2*int(c<=lb+width)+4*int(c%100==0) for c in range(lb-101,lb+width+102)}
  assert set(masks)==want
F=select(json.loads((rep/'first7.json').read_text())['rows']);k='first:H1:H1:1';r=rows[k];e=json.loads(r['evidence']);A,D=terms(r)
source(k,r,e,F[k]);reject('offset',lambda:source(k,r,dict(e,line=e['line']+1),dict(F[k],line=e['line']+1)))
reject('different formula',lambda:source(k,dict(r,statement=r['statement'].replace('17','16')),e,F[k]))
reject('sign swap',lambda:branches({k:r},{k:dict(F[k],label='17 -> [0]')}))
reject('false goal',lambda:fp.inspect(A,D,dict(e,goal='unsat')))
reject('false deletion',lambda:fp.inspect(A,D,dict(e,drops=['unsat']*len(A))))
reject('false core',lambda:fp.inspect(A,D,dict(e,core=['row_0'])))
k='first:Z4:Z4:2';r=rows[k];A,D=terms(r);e=json.loads(r['evidence']);p=fp.inspect(A,D,e)
reject('false fact partition',lambda:fp.inspect(A,D,dict(e,facts=[])))
forms={k:replay.read(r['statement'])};obs=dict(id=k,atoms=A,analysis=p,sorts=D,positive_releases=release(A,D,e['double'][0]),unit=fp.attack(A,D),contrast=None)
replay.check(forms,obs);bad=copy.deepcopy(obs);bad['analysis']['corrections'][0]['witness']['old']='0'
reject('bad repair witness',lambda:replay.check(forms,bad))
bad=copy.deepcopy(obs);bad['positive_releases'][1]['replacement']='401'
reject('bad slot repair',lambda:replay.check(forms,bad))
print('11 rejections; 54 residue grids; rank and sort controls OK')
