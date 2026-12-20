import os,sys
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
import reach_panel1 as rp
import many

def jobs():
    for m,a,n,c,e,q in many.cases():
        if m!="cores":continue
        tree=a in ("chain","fork")
        r,v,b,x=rp.profile(n,e,q,tree);f,p,h=rp.problem(x,tree)
        ps=set(p);assert len(ps)==len(p) and ps<=b and all(len(ps&s)<=1 for s in x.values())
        yield a,n,e,q,r,v,b,x,f,p,h
if __name__=="__main__":
    print(rp.bundle([(h,p) for *_,p,h in jobs()]),end="")
