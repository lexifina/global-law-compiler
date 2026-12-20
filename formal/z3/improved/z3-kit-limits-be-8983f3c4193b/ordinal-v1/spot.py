# One selected printed integer, not all tokens
import sys,json,re
for line in sys.stdin.buffer:
 key,a,b,j=json.loads(line)
 def one(s):
  v=re.findall(rb'[0-9]+',s.encode())
  return int(v[j]) if j<len(v) else None
 print(json.dumps([key,[] if one(a)==one(b) else [j]]))
