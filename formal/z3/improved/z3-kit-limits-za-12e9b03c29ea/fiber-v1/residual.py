"""Blind method R: retain signed table and missing overlap bits."""
import sys,json
for line in sys.stdin:
 k,l,h,before,after=json.loads(line)
 def paint(intervals):
  v=0
  for s,t in intervals:v|=(2**(t-s+1)-1)<<s
  return v&((1<<(h+1))-(1<<l))
 def read(pair):
  x,y=map(paint,pair);return x&~y,y&~x,x&y
 print(json.dumps([k,list(map(read,before))!=list(map(read,after))]))
