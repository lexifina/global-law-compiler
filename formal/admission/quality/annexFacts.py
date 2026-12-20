"""Authoritative input constructor; no law from CLI. Only dual-reading matched frozen source."""
import subsets as ss
import alignAnnex
from checks import *
from dataclasses import dataclass
from fractions import Fraction

@dataclass(frozen=True)
class Data:
    w:tuple
    printed:tuple
    c:tuple
    p:tuple
    total:int
    names:tuple
    def __post_init__(self):
        n=len(self.names)
        require(len(set(self.names))==len(self.w)==len(self.printed)==n and sum(self.w)==self.total,'members')
        require(len(self.p)==len(self.c)==2,'labels')
        require(all(type(v)==int and v>0 for vs in [self.w,self.printed,self.p,self.c]for v in vs),'scale')
        require(max(self.p)<100 and max(self.c)<self.total,'bounds')
    @property
    def groups(self):return ss.Domain(self.w,self.c)
    @property
    def n(self):return len(self.names)
    def verify(self,g,d):
        require(type(d)==int and d>=0 and len(g)==self.n and sum(g)==100*10**d and all(type(y)==int and y>=0 for y in g),'weights')
        limits=list(self.groups.extremes(g))
        for ((l,m),(a,n)),c,p in zip(limits,self.c,self.p):
            require(ss.amount(self.w,m)<c<=ss.amount(self.w,n),'partition')
            require(ss.amount(g,m)==l<p*10**d<=a==ss.amount(g,n),'oracle')
        return limits

def held():
    require(alignAnnex.compare()==(96,138),'readings')
    return Data(*(tuple(v)if type(v)==list else v for v in ss.load()))

def room(data,d):
    """Rounding error per subset at most n ticks. Detector includes equality both ways."""
    b=10**d;delta=max(abs(c*100-p*data.total)for c,p in zip(data.c,data.p))
    return (data.n*data.total+b*delta)//(100*b)

def windows(data,r):
    return sorted(data.groups.near(r),key=lambda q:(abs(2*q[0]+1),q[1],q[2]))

def summands(items,m):return [v for i,v in enumerate(items) if m>>i & 1]

def linear(data,d,row):
    k,j,m=row
    require(0<=m<2**data.n and 0<=j<len(data.p)and ss.amount(data.w,m)==data.c[j]+k,'clause source')
    sign=1 if k>=0 else -1
    return [sign*((m>>i)&1)for i in range(data.n)],sign*data.p[j]*10**d+int(sign<0)
