from extcheck import *
from itertools import combinations_with_replacement,product
from strong import ask

def checkratios():
 keys='yes cast present all'.split();nchecks=0
 for n in range(1,10):
  rows=[dict(zip(keys,[a,b,c,n])) for a,b,c in combinations_with_replacement(range(n+1),3)]
  for quorum in range(n+1):
   for x,y in product(keys,repeat=2):
    allratios=[Fraction(r[x],r[y]) for r in rows if r['present']>=quorum and r[y]]
    assert allratios
    a,b=levelbound(dict(size=n,quorum=quorum,numerator=x,denominator=y))
    assert Fraction(a,b)==max(allratios);nchecks+=1
 print(nchecks,'ordered ratio maxima vs exhaustive nested population enumeration')

def trial():
 tests=[]
 def push(k,op,**args):
  r=ask(k,op,**args);assert r['status']!='unknown',r['words']
  q=dict(op=op,kind=k,args=args,status=r['status'],answer=r)
  got=collections.Counter()
  for m,gen in enumerate([check,emit]):
   for tag,v,c in gen(q):
    tests.append((m,v if type(v)==str else ' '.join(map(str,v)),str(int(c))));got[tag]+=1
  assert got['base'] and (r['status']=='candidate' or got['control'])
 for n in [2,3]:
  for op in ('vote','over'):
   for x,y in [('yes','cast'),('cast','yes'),('all','present')]:
    for r,s in [('1/2',False),('1',True),('2',False)]:push('A',op,size=n,quorum=n-1,numerator=x,denominator=y,ratio=r,strict=s)
 push('A','sum',parts=['1/3','2/3'],whole=1);push('A','quorum',required=3,size=3)
 push('C','window',start='2000-02-29',end='2000-03-01')
 for edges in [[['x','x']],[['x','y'],['y','z']],[['x','y'],['y','z'],['z','x']]]:push('C','order',edges=edges);push('D','cycle',edges=edges)
 for val in ['10','11','-1','1/3']:
  push('B','ladder',values=[-1,'1/4',val]);push('B','bounds',lower='9',upper=val)
  push('E','moved',cited='01',actual=val)
 push('E','moved',cited='01',actual='1')
 for x in [[],['a'],['b','a']]:
  for need in [['a'],['b','a']]:push('E','meaning',need=need,provides=x)
 for st in [1,'1/2',0]:
  off='19/2' if st!=1 else '9'
  for b in [None,'9','10',off]:
   push('D','guard',ranges=[['10',None],['2',b]],step=st)
   push('D','guard',ranges=[[None,b]],unless=[[None,off],[10,None]],step=st)
   push('D','guard',ranges=[['9',None]],unless=[[b,None]],step=st)
   push('D','guard',ranges=[[1,8],[3,b]],unless=[[3,5],[5,8]],step=st)
   push('F','clash',left=[None,b],right=['10',None],a='must',b='must_not',step=st)
   push('F','wider',child=[None,b],basis=[None,'10'],step=st)
   for mode in ('gap','overlap','either'):
    push('B','bands',lo='3',hi=11,bands=[['3',b],['10','11']],step=st,test=mode)
    push('B','bands',lo=None,hi=None,bands=[[None,b],['10',None]],step=st,test=mode)
 try:direct('bands',dict(lo=1,hi=2,bands=[[1,'1.1']]))
 except ValueError:pass
 else:raise AssertionError('off grid')
 for i,cwd,driver in [(0,'.','direct.sh'),(1,'../formal-bulk','lean.sh')]:
  lines=[v for m,v,c in tests if i==m];want=[c for m,v,c in tests if i==m]
  replies=subprocess.run(['bash',driver],cwd=cwd,input='\n'.join(lines)+'\n',text=True,stdout=subprocess.PIPE,timeout=30,check=True).stdout.splitlines()
  assert len(want)==len(replies)
  for v,w,r in zip(lines,want,replies):assert r==w,(v,w,r)
  print(driver,len(replies),'agreed')
if __name__=='__main__':checkratios();trial()
