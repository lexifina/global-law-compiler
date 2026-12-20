"""Count ordered pairs of distinct clipped-set choices.
One nonempty closed integer interval per side BEFORE clipping. Any subset of
endpoints may be fixed to points in the box, the others range over Z. Count
classes, not integer assignments, and do not infer probabilities from counts.
"""
from functools import lru_cache

def count(l,h,starts,ends):
    # Intersection of constraints on a single clipped set. A retained endpoint
    # in [l,h] survives clipping, so the set cannot be empty in that case.
    if len(starts)>1 or len(ends)>1: return 0
    if starts and ends: return int(next(iter(starts))<=next(iter(ends)))
    if starts: return h-next(iter(starts))+1
    if ends: return next(iter(ends))-l+1
    n=h-l+1
    return n*(n+1)//2+1 # realised empty by [l-1,l-1]

@lru_cache(None)
def profile(l,h,z,mask):
    assert len(z)==4 and all(type(t)==int for t in (l,h,*z,mask)) and 0<=mask<16
    a,b,c,d=z
    assert l<=a<=b<=h and l<=c<=d<=h
    u,v,w,y=({x} if mask&(1<<i) else set() for i,x in enumerate(z))
    A=count(l,h,u,v); B=count(l,h,w,y)
    common=count(l,h,u|w,v|y)
    eA=int(not(u or v)); eB=int(not(w or y))
    assert 0<=common<=min(A,B)
    # Entries: no exclusive point; some exclusive point; subsets of those
    # entries respectively realised only by adding the empty clipped choice.
    return common,A*B-common,eA*eB,eA*(B-eB)+eB*(A-eA)
