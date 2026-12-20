"""Blind B: integer bitmaps and relative complements. Domain of test cards is nonnegative."""
import sys,json
def paint(span):
 start,end=span
 if not 0<=start<=end:raise ValueError
 return ((1<<(end-start+1))-1)<<start
def union(items):
 result=0
 for span in items:result|=paint(span)
 return result
for raw in sys.stdin:
 k,bounds,first,second,lhs,rhs=json.loads(raw)
 domain=paint(bounds); f=domain&paint(first);s=domain&paint(second);shared=f&s
 answers=[f-shared,s-shared];given=[union(lhs),union(rhs)]
 print(json.dumps([k,[side for side,value,claim in zip('AB',answers,given) if value!=claim]]))
