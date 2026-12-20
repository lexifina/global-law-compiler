"""Fixture integrity test on generated text, not statutory grounding.
Test predictions follow the operator's stated contract; never score independent reading.
"""
import json,random,re,hashlib,collections
from pathlib import Path as P
import sys
sys.path.insert(0,'../tools')
from credit import direct
flag=direct()

def parse(raw):
 # Standalone clause parser, no adjacent eval line or second source.
 fields=raw.split()
 assert len(fields)==11 and fields[:4]==[b'example',b':',b'check',b'1'] and fields[6]==b'=' and fields[8:]==[b':=',b'by',b'decide']
 a,b,v=fields[4],fields[5],fields[7];assert a.isdigit() and b.isdigit() and v in (b'true',b'false')
 return (int(a),int(b)),v==b'true'

def compare(packet):
 (a,b),v=parse(packet)
 return flag(a,b)==v

def render(a,b,v):return f'example : check 1 {a} {b} = {str(v).lower()} := by decide'.encode()

def packet(e):
 r=e['fixture'];buf=P(r['path']).read_bytes();t=r['example'];j=t['start'];n=t['end']
 def digest(b):return hashlib.sha256(b).hexdigest()
 assert digest(buf)==r['sha256'] and digest(buf[j:n])==t['sha256']
 raw=buf[j:buf.index(b'\n',n)];(x,y),v=parse(raw)
 assert [x,y]==e['background'] and raw==render(x,y,v)
 yield raw,'original',True
 yield render(y,x,v),'transpose',True
 yield render(x,y,not v),'wrong sign',False
 for side in [0,1]:
  pair=[x,y];pair[side]=pair[1-side]+int(v)
  yield render(*pair,v),'operand only',False
  # Here a common-source defect passes an internally consistent example check.
  yield render(*pair,not v),'operand and sign',True
  equal=[x,y];equal[side]=equal[1-side];different=equal.copy();different[side]+=1
  for t,w in [(equal,True),(different,False)]:
   yield render(*t,w),'clean twin label',True
   yield render(*t,not w),'swapped twin label',False

deck=[p for l in open('evidence.jsonl')for p in packet(json.loads(l))]
random.Random(78).shuffle(deck)
results=[compare(b) for b,_,_ in deck]
counts=collections.Counter()
for (_,label,want),got in zip(deck,results,strict=True):
 assert got==want;counts[label]+=1
print('fixture trials',len(deck),dict(sorted(counts.items())))
