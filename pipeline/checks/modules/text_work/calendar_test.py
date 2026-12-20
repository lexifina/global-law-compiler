"""Isolate the calendar part of the group filter and test actual decoder offsets."""
from pathlib import Path
import sys,pyarrow as pa,pyarrow.compute as pc,datetime,collections
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import text as r
c=collections.Counter();oldmiss=collections.Counter();newmiss=collections.Counter()
old=(r'(?i)(?:day|di|dimanche|feira|sábado|domingo|lunes|martes|miércoles|jueves|viernes|dì|tag|woch|dag|luni|marți|miercuri|joi|vineri|sâmbătă|duminică)[ ,\n\t]+[0-9]')
gate=(r.CHECKS['nc-02']['gate'])
for l in r.D:
 for day,w in enumerate(r.D[l]):
  for digits,d in [('ascii','9'),('full','９'),('changed_day','8')]:
   for i in range(9):
    for w0 in [w,w.upper()]:
     phrase=w0+' '*i+d+' '+r.M[l][0]+' 2025'
     t='№ '+phrase+'.'
     c['total']+=1
     hits=list(r.weekday(t,l));assert bool(hits)==(1<=i<=6 and day!=int(d)-6),(t,hits)
     if hits:
      assert len(hits)==1 and t[hits[0][1]:hits[0][2]]==phrase
      c['planted']+=1
      if not pc.match_substring_regex(pa.scalar(t),pattern=old).as_py():oldmiss[l,w,digits]+=1
      if not pc.match_substring_regex(pa.scalar(t),pattern=gate).as_py():newmiss[l,w,digits]+=1
print(c,'old missed',sum(oldmiss.values()),'active missed',sum(newmiss.values()))
print('missed with ASCII digit:',[w for l,w,d in newmiss if d=='ascii'])
assert not newmiss, list(newmiss)[:5]
