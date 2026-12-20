"""Fail closed on changes to copies, never edit the underlying fixtures."""
from attack import *
from sources import formula
from copy import deepcopy as cp
import replay
assert __debug__
S=select(map(json.loads,open('sources.jsonl')))
P=select(map(json.loads,open('evidence.jsonl')))
F={i:replay.parse(s) for i,s in S.items()}
i='nation:F1:F10:0';r=rows[i];s=S[i];p=P[i]
u={k:v for k,v in s.items() if k not in ['smt','header','audit_tier_sha','route','direct','start','end']}
assert all(s[k]==v for k,v in formula(r,u).items());replay.validate(F,p)
assert json.loads(json.dumps(inspect(i,p['twin'])))=={k:v for k,v in p.items() if k!='aliases'}
blocked=[]
def reject(label,f,*args):
 try:f(*args)
 except AssertionError:blocked.append(label);return
 raise RuntimeError('accepted '+label)
reject('duplicate id',select,[*S.values(),s]);reject('missing id',select,list(S.values())[1:])
reject('source hash',formula,r,dict(u,sha='0'*64))
reject('formula hash',formula,r,dict(u,formula_sha='0'*64))
reject('wrong line',formula,r,dict(u,line=s['line']+1))
# Keep leaf, evidence, statement and their internal hashes in step; stored bytes must disagree.
new=s['smt'].replace('(<= 0 x 1)','(<= 0 x 2)');assert new!=s['smt']
e=dict(json.loads(r['evidence']),formula=new)
reject('coherent substitution',formula,dict(r,statement=new,evidence=json.dumps(e)),dict(u,formula_sha=H(new.encode())))
for key,bad in [('full',dict(x='0')),('full',dict(x='3/2')),('twin',i),('background',dict()),('type',dict(x='Real'))]:
 reject(key+str(bad),replay.validate,F,dict(p,**{key:bad}))
a=cp(p);a['contrast']['after']=True;reject('contrast',replay.validate,F,a)
a=cp(p);a['masks']['7']['x']='2';reject('truth profile',replay.validate,F,a)
a=cp(p);a['slots'][0]['value']='9';reject('leaf',replay.validate,F,a)
a=cp(p);a['edits'][1]['added']['x']='1';reject('drop witness',replay.validate,F,a)
a=cp(p);a['slots'][1]['edited'][1]['witness']['x']='3';reject('edit witness',replay.validate,F,a)
for path,bad in [(('r',),'unsat'),(('drops',0),'unsat'),(('double',0,'slots',0),'1 == slot_0'),(('double',0,'drop',0),'unsat'),(('double',0,'erased',0),'unsat')]:
 e=json.loads(r['evidence']);a=e
 for k in path[:-1]:a=a[k]
 assert a[path[-1]]!=bad;a[path[-1]]=bad
 try:
  rows[i]=dict(r,evidence=json.dumps(e));reject(str(path),inspect,i,p['twin'])
 finally:rows[i]=r
print('rejected',len(blocked),'damaged controls')
