from cert_read import row,verify,json,gzip,check,itertools
import random,sys,subprocess

def rows():
 for n in (1,2,3):
  for b in range(2):
   with gzip.open(f'cert{n}{b}.gz')as f:d=json.load(f)
   check((d['n'],d['b'])==(n,b))
   for l,r in d['runs'].items():
    if 'model'in r:yield 'SAT',verify(n,b,l,r['model'])
 for b in range(2):
  yield 'empty',row(b,[],[],[],[],[],True)
  for A,O,W in [([0]*3,[1,0,0],[[0,1,1],[1,0,0],[1,0,0]]),([0]*3,[2,0,0],[[0,1,1],[1,0,0],[1,0,0]]),([0]*3,[0]*3,[[0,0,1],[1,0,0],[0,1,0]])]:
   for m in itertools.product([0,1],repeat=3):
    for r in [(0,0,0),(2,1,1),(0,1,1)]:yield 'controls',row(b,A,O,m,r,W,None)
  for n in range(1,7):
   W=[[int(i==j+1)for j in range(n)]for i in range(n)]
   for exp in [0,120]:
    A=[b*10**exp]+[0]*(n-1);O=[1-b]+[0]*(n-1)
    yield 'chain',row(b,A,O,[b]*n,list(range(n)),W,True)
    if n>1:yield 'wrong rank',row(b,A,O,[b]*n,[0]*n,W,None)
 rng=random.Random(7613)
 for _ in range(300):
  n=rng.randrange(1,7);I=range(n);m=lambda k:[rng.randrange(k)for i in I]
  yield 'random',row(rng.randrange(2),m(6),[j+1 for j in m(4)],m(2),m(n),[[rng.randrange(3) if i!=j else 0 for j in I]for i in I],None)
 for s in ['1 1 2 0 1 1 1','1 1 0 0 1 1 0','0 2','7 0','1 1 2 0 1 1','1 1 1 0 2 1 0','2 x','0 1 1','0 -1']:
  yield 'invalid shape',(s,'x')

def test(cmd):
 Q=list(rows());data=''.join(a+'\n'for _,(a,b)in Q);c={}
 results=subprocess.run([*cmd,'--run','Check.lean'],input=data,text=True,stdout=subprocess.PIPE,timeout=20,check=True).stdout.splitlines()
 for (k,(a,b)),s in zip(Q,results,strict=True):
  if s!=b:raise ValueError((k,a,s,b))
  if k=='wrong rank':check(b[0]=='0')
  v=c.setdefault(k,[0,0,0]);v['10x'.index(s[0])]+=1
 print(len(Q),'streams (pass, fail, format)',c)
if __name__=='__main__':test(sys.argv[1:])
