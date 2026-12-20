"""Two label-free consistency tests on proposed generated clauses. No claim of legal independence."""
import json,re,sys

def arithmetic(text,pair):
 a,b,v=re.fullmatch(r'example : check 2 (\d+) (\d+) = (true|false) := by decide',text).groups()
 return (v=='true')==(int(a)<1 or int(b)<int(a))

def pinned(text,pair):
 x,y=pair;parts=text.split();assert parts[:4]==['example',':','check','2'] and parts[6]=='=' and parts[8:]==[':=','by','decide']
 return parts[4:6]==[str(x),str(y)] and parts[7]==('false' if x in range(1,y+1) else 'true')

for line in sys.stdin:print(int({'arithmetic':arithmetic,'pinned':pinned}[sys.argv[1]](*json.loads(line))))
