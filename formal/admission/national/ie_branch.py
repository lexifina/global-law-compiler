"""Separate formulation. Eliminate incident totals, scale 55/100 down to 11/20,
orient losses and prove both bounds via the weaker marginal constraints."""
from dual import *
from ie_replay import base

def trial():
 a,b,i,o,s,t,x,y=vs=z.Ints('r q common blank reps elsewhere joint missing')
 p=Pair(vs);r=p.run
 n=a+b+i+o; total=s+t+x+y
 d=[a>=0,b>=0,i>=0,o>=0,s>=a,t>=b,x>=i,y>=o,z.Or(i>0,x==0),z.Or(o>0,y==0)]
 # Pre-determined losses imply top has at least two governors, bottom more in each column, but fewer shares
 edges=[a>=2,b>=a+2,s>=t+2,2*x+2*base*i>=s+t+4*y+base*(a+b+4*o),9*(t+x)<11*(s+y),s+x+base*(a+i)<2*(t+y+base*(b+o))]
 r('low-count',d+edges+[n<8],'unsat');r('low-stock',d+edges+[total<15],'unsat');r('low-both',d+edges+[n==8,total<564],'unsat')
 r('joint',d+edges+[total==564,n==8],'sat');r('attained',d+edges+[total==15],'sat')
 for j,c in enumerate(edges):r('delete'+str(j),d+edges[:j]+edges[j+1:]+[z.Or(n<8,total<15,z.And(n==8,total<564))])
 p.save('branch-ie.gz');Path('branch-ie.gz.new').rename('branch-ie.gz');print([k for k,v in p.out.items() if k.startswith('delete') and v['z3']=='unsat'])
if __name__=='__main__':trial()
