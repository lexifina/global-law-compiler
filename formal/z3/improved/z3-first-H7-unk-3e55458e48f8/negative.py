from base import *
from challenge import basis
import copy

def rejects(f,*args):
 try:f(*args)
 except (AssertionError,ValueError,KeyError):return
 raise RuntimeError('accepted damaged input')

q,F,C,d,c=inputs();bands,points=decode(c)
k='first:H7:H7:5';r=rows[k];e=json.loads(r['evidence']);s=source(k,r,e,F[k])
assert c[k]['indices']==[] and points[1000]==[]
rejects(source,k,dict(r,statement=r['statement'].replace('999','998',1)),e,F[k])
rejects(source,k,r,e,dict(F[k],line=e['line']+1))
rejects(attack,k,r,s,C[k],dict(q[k],excellent=True),c[k])
rejects(attack,k,r,s,dict(C[k],cert=[]),q[k],c[k])
rejects(branches,rows,{**F,k:dict(F[k],label='1000 -> [0]')})
rejects(branches,{**rows,k:dict(r,statement=r['statement'].replace('999','1000',1))},F)
rejects(basis,bands,{**points,1000:[0]})
x=copy.deepcopy(e);x['double'][0]['slots'][0]='0 == slot_0'
rejects(attack,k,dict(r,evidence=json.dumps(x)),s,C[k],q[k],c[k])
x=copy.deepcopy(e);x['drops'][0]='unsat'
rejects(attack,k,dict(r,evidence=json.dumps(x)),s,C[k],q[k],c[k])
print('rejected 9 corrupted controls')
