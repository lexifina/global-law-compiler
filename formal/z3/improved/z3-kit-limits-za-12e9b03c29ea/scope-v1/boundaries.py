"""Blind A: partition into cells at every start and one past every end."""
import sys,json
for line in sys.stdin:
 token,(left,right),a,b,x,y=json.loads(line);flags=set(); global_expected=False
 cuts={left,right+1}
 for u,v in [a,b]+x+y:cuts.update([u,v+1])
 for cut in sorted(cuts):
  active=left<=cut<=right
  u=(a[0]<=cut<=a[1]);v=(b[0]<=cut<=b[1]);global_expected|=active and u!=v
  for name,claim,correct in [('A',x,active and u and not v),('B',y,active and v and not u)]:
   if any(lo<=cut<=hi for lo,hi in claim)!=correct:flags.add(name)
 print(json.dumps([token,sorted(flags),global_expected!=bool(x or y)]))
