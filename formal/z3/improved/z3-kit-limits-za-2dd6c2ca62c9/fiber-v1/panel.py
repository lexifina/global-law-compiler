"""Frozen diagnostic on the *actual* ordered original and twin versus rule-level changes."""
import json,gzip,sys
from pathlib import Path as P
sys.path.insert(0,'../../tools')
from fiber_limits1 import wire,H
from anchor_limits1 import challenge,shape,baseline
assert __debug__ and sys.argv[1:] in [['build'],['check']]
deck={};key={}
for s,n in zip(json.load(gzip.open('../sources.json.gz'))['rows'],map(json.loads,open('evidence.jsonl')),strict=True):
 i=s['id'];l,h=s['domain'];x,y=n['private'];k=n['split_index'];assert n['id']==i
 def order(pair):return pair if k==0 else pair[::-1]
 base=order(baseline(x,y));assert json.loads(wire(base))==[[t[u] for u in 'ab'] for t in [s['rules'],s['twin']['rules']]]
 for kind,pair in challenge(l,h,x,y).items():
  shape(pair);target=order(pair);token=H(wire(['z3-2005',kind,i]));assert token not in deck
  deck[token]=[token,l,h,base,target];key[token]=[i,kind,kind not in {'clean','padding','duplicate'}]
for file,b in [('deck.gz',gzip.compress(b''.join(wire(deck[t])+b'\n' for t in sorted(deck)),mtime=0)),('key.json',wire(key)+b'\n')]:
 if sys.argv[1]=='check':assert b==P(file).read_bytes()
 else:
  with open(file,'xb') as f:f.write(b)
