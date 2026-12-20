"""Blind method D: compare ordered directed tables, not just existential flags."""
import sys,json
for line in sys.stdin:
 k,l,h,a,b=json.loads(line)
 def mark(z):
  A,B=z
  for t in range(l,h+1):yield int(any(x<=t<=y for x,y in A))-int(any(x<=t<=y for x,y in B))
 print(json.dumps([k,any(list(mark(r))!=list(mark(s)) for r,s in zip(a,b,strict=True))]))
