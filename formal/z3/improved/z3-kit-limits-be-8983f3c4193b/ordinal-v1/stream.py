# Whole sequence, exact lexemes
import sys,json,itertools
for line in sys.stdin:
 key,a,b,_=json.loads(line)
 def walk(t):
  for digit,group in itertools.groupby(t,lambda c:c.isascii() and c.isdecimal()):
   if digit:yield ''.join(group)
 print(json.dumps([key,[i for i,(x,y) in enumerate(itertools.zip_longest(walk(a),walk(b))) if x!=y]]))
