from fractions import Fraction as Q
def leaves(t,p=()):
 if type(t)==Q or type(t)==bool:yield p,t
 if type(t)==tuple:
  for i,x in enumerate(t[1:],1):yield from leaves(x,p+(i,))

def replace(t,p,v):
 if not p:return v
 i=p[0];return t[:i]+(replace(t[i],p[1:],v),)+t[i+1:]

