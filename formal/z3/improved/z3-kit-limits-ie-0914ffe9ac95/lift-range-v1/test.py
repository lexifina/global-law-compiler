# literal set oracle, not a legal question
import sys,itertools as it
from pathlib import Path
sys.path.insert(0,str(Path('../../tools').resolve()))
from clipcount1 import profile
assert __debug__
# Every outside endpoint may be contracted monotonically to l-1 or h+1
# preserving all locked coordinates and membership at each x in the box.
# Test all interior source intervals, including box-touching and singleton ones.
cases=misses=positives=zero_mutant=hit_mutant=0
for n in range(1,6):
    l=-2;h=l+n-1;box=range(l,h+1)
    src=list(it.combinations_with_replacement(box,2))
    cells=[(a,b,frozenset(x for x in box if a<=x<=b)) for a,b in it.combinations_with_replacement(range(l-1,h+2),2)]
    def options(s,k):
        return {v for a,b,v in cells if (not k&1 or a==s[0]) and (not k&2 or b==s[1])}
    for a,b,m in it.product(src,src,range(16)):
        counts=[0]*4
        for u,v in it.product(options(a,m&3),options(b,m>>2)):
            j=int(bool(u^v));counts[j]+=1
            if not u or not v: counts[j+2]+=1
        actual=profile(l,h,a+b,m);assert tuple(counts)==actual
        cases+=1
        if m==15: assert actual[2:]==(0,0)
        # Two faulty implementations: omit the empty set, or replace <= by
        # strict < at a fixed equal pair in the common-set intersection.
        without_empty=[counts[0]-counts[2],counts[1]-counts[3]]
        zero_mutant+=int(without_empty!=counts[:2]);positives+=int(m&3==0 or m&12==0)
        if m==15 and a==b:
            wrong=int(a[0]<a[1]);hit_mutant+=int(wrong!=actual[0]);misses+=int(a[0]==a[1])
assert zero_mutant==positives>0 and hit_mutant==misses>0
print('Literal profiles',cases,'empty omitted detected',zero_mutant,'strict end detected',hit_mutant)
