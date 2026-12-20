"""label-free integer query reviewers. Run individually with -I -B."""
import sys,json
assert __debug__
if sys.argv[1]=='runs':
 sys.path.insert(0,'../../tools')
 from mixed_plain1 import runs as assess
else:
 assert sys.argv[1]=='cuts'
 sys.path.insert(0,'../../../../../kit/formal')
 from replay import replay
 def assess(t,d,r):return replay(t,r,d)[0]['eligible' if t=='impossible' else 'hit']
for packet in sys.stdin.buffer:
 t,d,r=json.loads(packet)
 print(json.dumps(assess(t,d,r),separators=(',',':')))
