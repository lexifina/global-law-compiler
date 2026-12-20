"""Second syntax/evaluation implementation; same author and same producer input.
Not a second law reader. Checks positive witnesses; does not certify UNSAT."""
import operator as op,re,json
from fractions import Fraction as Q
from pathlib import Path

def read(s):
 tokens=iter(re.findall(r'[()]|[^()\s]+',s))
 def node(x):
  if x!='(':
   if x in ('true','false'):return x=='true'
   return Q(x) if x[0].isdigit() else x
  L=[]
  while (item:=next(tokens))!=')':L.append(node(item))
  return L
 tree=node(next(tokens));assert list(tokens)==[] and tree[0]=='assert' and len(tree)==2
 def flatten(v):
  if type(v)==list and v[0]=='and':
   for x in v[1:]:yield from flatten(x)
  else:yield v
 top=tree[1]
 if type(top)==list and top[0]=='exists':
  assert top[1]==[['r','Real']];return [['and',top[2]]]
 return list(flatten(top))

funcs={'xor':op.xor,'=':op.eq,'<':op.lt,'>':op.gt,'<=':op.le,'>=':op.ge,'*':op.mul,'mod':op.mod,'-':op.neg,'not':op.not_,'and':lambda *a:False not in a,'or':lambda *a:True in a}
def truth(form,w):
 def calc(v):
  if type(v)==str:return env[v]
  if type(v)!=list:return v
  return funcs[v[0]](*(calc(x) for x in v[1:]))
 env={k:({'True':True,'False':False}[v] if v in ('True','False')else Q(v))for k,v in w.items()}
 result=[calc(t)for t in form];assert all(type(x)==bool for x in result)
 return sum((1<<i)for i,b in enumerate(result)if b)

def all_true(A,w):return truth(A,w)==(1<<len(A))-1

def alter(A,path,x,y):
 import copy
 F=['and']+copy.deepcopy(A);node=F
 for i in path[:-1]:node=node[i]
 assert str(node[path[-1]])==x and x!=y
 node[path[-1]]=Q(y);return F[1:]

def check(forms,p):
 A=forms[p['id']];a=p['analysis'];D=p['sorts'];U=(1<<len(A))-1
 assert len(A)==len(a['edits'])==len(p['atoms'])
 def tested(B,w):
  assert set(w)==set(D)
  for k,s in D.items():
   v=w[k];assert (s=='Bool')==(v in ('True','False'))
   if s=='Int':assert Q(v).denominator==1
  return truth(B,w)
 for m,w in a['masks'].items():assert tested(A,w)==int(m)
 if a['full']!=None:assert tested(A,a['full'])==U
 for case in a['corrections']:assert tested(A,case['witness'])==U-sum(1<<i for i in case['delete'])
 for j,edit in enumerate(a['edits']):
  if (w:=edit['drop_adds'])!=None:assert tested(A,w)==U^(1<<j)
  if (w:=edit['negation_killed_at'])!=None:assert tested(A,w) in (U,U^(1<<j))
 for t in p['positive_releases'].values():
  B=alter(A,t['path'],t['old'],t['replacement']);w=t['input'];assert tested(A,w)!=U==tested(B,w)
 u=p['unit'];B=alter(A,u['path'],u['was'],u['now'])
 if (w:=u['separation']):assert (tested(A,w['input'])==U)==w['before']!=w['after']==(tested(B,w['input'])==U)
 if (b:=p['contrast']):
  w=b['witness'];assert all_true(forms[b['base']],w['input'])==w['before']!=w['after']==all_true(A,w['input'])

def run():
 S={r['id']:read(r['smt']) for r in map(json.loads,Path('sources.jsonl').read_text().splitlines())}
 n=0
 for r in map(json.loads,Path('evidence.jsonl').read_text().splitlines()):check(S,r);n+=1
 assert n==len(S)==130;print('second evaluator: 130 witness sets')
if __name__=='__main__':run()
