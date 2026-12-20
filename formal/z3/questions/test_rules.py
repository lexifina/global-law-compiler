import random,re,itertools as it
from route import *
from fast import solve,replay,classify
neg=dict(dup='1 2 3',skip='1 2 3',repeat='X Y X',omit='A B / X B Y',balance='(())',ne='A / A',absent='X / X Y',date='2000-02-29',weekday='2026-12-16 / 2',length='1000',sum='100 / 60 40',gt='3 / 4',product='100 11 10 2 121',gap='0 6 / 0 2 3 6',empty='0 6 6 9',sat='1 ; -1 2',diff='1 2 5 2 1 -5',capacity='5 / 5',outside='5 / 5 20',reach='2 4 / 2 3 3 4',clash='must / must',limit='5 / 5',sets='B A / A B',overlap='0 3 4 7',defeat='1 1 2 -1',cycle='0 1 1 2',fixed='2 F 1',floor='6 / 6',subset='A B / A',neither='0 / 1',both='1 / 0',short='1')
def fixture(k,yes=True):
 r=T[k];a=[s.split() for s in re.split(r' / | ; ',r['example'] if yes else neg[r['op']])];c=dict(type=k,id='test',source='test',purpose='fixture',extractor='fixtureA',second_by='fixtureB',rows=a,second=a,accepted=True,scope=r['requires'])
 if k in joined:
  side=dict.fromkeys(keys+['version','authority','priority','exceptions','viability'],'example');side.update(applies=True,survives=True);c.update(applications=[side,side],second_applications=[side,side])
 return c

def test(k):
 if T[k]['op'] in external:assert route({'type':k},False)['answer']=='unknown';return
 for b in [True,False]:
  q=lock(fixture(k,b));assert run_locked(q)['check_result']==b,k
  q['candidate']['source']='changed';assert route(q,False)['answer']=='unknown'
  q=fixture(k,b);q['second']=[['999']];assert route(q,False)['answer']=='unknown'
  if k in joined:
   q=fixture(k,b);q['applications'][1]={**q['applications'][1],'actor':'someone_else'};assert route(q,False)['answer']=='unknown'

def stress():
 r=random.Random(424);n=0
 def eq(op,a,expected=None):
  nonlocal n
  l=solve(op,a);v=replay(op,a,1000);assert l==v and (expected is None or l==expected),(op,a,l,v,expected);n+=1
 for _ in range(1000):
  i=lambda:r.randint(-5,5);seq=lambda:[i() for _ in range(r.randint(2,11))];pair=lambda:sorted((i(),i()));p=[pair() for _ in seq()];lo,hi=pair()
  eq('gap',((lo,hi),p),any(not any(a<=x<=b for a,b in p) for x in range(lo,hi+1)))
  eq('overlap',p,any(sum(a<=x<=b for a,b in p)>1 for x in range(-5,6)))
  eq('empty',p,not any(all(a<=x<=b for a,b in p) for x in range(-5,6)))
  eq('balance',''.join(r.choice('()') for x in seq()));a=seq();b=seq()
  for op in 'repeat omit dup sets subset'.split():eq(op,(a,b),check(op,(a,b)))
  eq('skip',a);eq('defeat',[(x,r.choice([1,-1])) for x in a]);eq('date',(r.randint(1,9999),r.randint(0,14),r.randint(0,32)))
  if _<100:
   e=[(i(),i()) for x in a];eq('cycle',e);eq('reach',([i(),i()],e));eq('diff',[(x,y,i()) for x,y in e]);eq('sat',[[i() or 1 for x in seq()] for y in a]);eq('fixed',[r.choice(['F','T','1','-1','2','-2']) for x in a])
 for k in range(1,4):
  for a in it.product(['F','T']+[str(j*h) for j in range(1,k+1) for h in (-1,1)],repeat=k):
   assert primary('fixed',a)==(classify(a)!=1);n+=1
 print('stress checks',n)
if __name__=='__main__':
 for k in T:test(k)
 print(len(T),'types OK');stress()
