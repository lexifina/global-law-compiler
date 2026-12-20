"""Exact reduction, witness and separator checking for a whole-population vector.
No solver or per-claim untrusted code used by these certificate checks.
"""
from annexFacts import *

def dot(a,b):
    require(len(a)==len(b),'width')
    return sum(x*y for x,y in zip(a,b))

def system(data,d,rows):
    require(type(d)==int and d>=0 and rows,'precision or empty')
    yield [1]*data.n,100*10**d
    masks=set()
    for r in rows:
        require(len(r)==3 and all(type(v)==int for v in r),'malformed')
        k,j,m=r;require(0<m<2**data.n-1 and (j,m)not in masks,'subset')
        masks.add((j,m));yield linear(data,d,r)

def fs(seq,n):
    require(len(seq)==n,'dimension');y=list(map(Fraction,seq))
    require(list(map(str,y))==list(seq),'canonical rationals');return y

def residue(M,i,x):
    a,b=M[i];return dot(a,x)-b

def dual(data,d,rows,mult):
    M=list(system(data,d,rows));y=fs(mult,len(M))
    require(y[0]!=0 and all(v>0 for v in y[1:]),'dual support')
    for col in zip(*(r for r,s in M)):require(dot(col,y)==0,'annihilator')
    require(dot([s for r,s in M],y)==1,'contradiction')

def lower(data,d,c):
    rows=c['rows'];M=list(system(data,d,rows));dual(data,d,rows,c['dual'])
    require(len(c['drop'])==len(M),'deletions')
    for i,s in enumerate(c['drop']):
        x=fs(s,data.n)
        for j in range(len(M)):
            gap=residue(M,j,x)
            require((gap==0 if j==0 else gap>=0)==(i!=j),'deletion not critical')
    for row,s in zip(rows,c['freedom']):
        k,j,m=row
        for bit,x in enumerate(s):
            require(len(x)==data.n and all(type(v)==int and v>=0 for v in x)and sum(x)==100*10**d,'simplex')
            require((ss.amount(x,m)>=data.p[j]*10**d)==bool(bit),'reachability')
        require(len(s)==2,'both signs')
    require(len(c['freedom'])==len(rows),'reachability dimension')

def check(data,c):
    d=c['precision'];x=c['ticks'];lim=data.verify(x,d);lower(data,d-1,c)
    return lim

def reachable(data,d,rows):
    def point(bit,m):
        i=next(i for i in range(data.n) if ((m>>i)&1)==bit)
        return [int(i==j)*100*10**d for j in range(data.n)]
    return [[point(bit,m)for bit in (0,1)]for k,j,m in rows]

def floors(data,d):return [100*10**d*w//data.total for w in data.w]

def nearby(data,d):
    f=floors(data,d)
    # No floor-error bound enters the final all-subsets acceptance check.
    for k,j,m in windows(data,room(data,d)):
        v=data.p[j]*10**d-ss.amount(f,m)
        if (v>0 if k>=0 else v<=m.bit_count()):yield k,j,m,v
