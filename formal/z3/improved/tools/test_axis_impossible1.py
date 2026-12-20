"""Exhaust small signed boxes via literal sets; invoke from group directory."""
from pathlib import Path
from itertools import product,combinations
assert __debug__
# Exercise exactly the same module functions; do not run its group file I/O.
src=Path('../tools/axis_impossible1.py').read_text().split("\nrows=json.load(gzip.open('sources.json.gz'))")
assert len(src)==2
import sys
sys.argv[1:]=['check'];exec(compile(src[0],'axis_impossible1.py','exec'))
D=range(-2,3);l,h=D[0],D[-1];n=0
for mode in ('point','forward','reverse'):
 def points(z):
  a,b=z
  if mode=='point':return {x for x in D if x==a and x<=b}
  if mode=='forward':return {x for x in D if a<=x<=b}
  return {x for x in D if b<=x<=a}
 for orig,twin in product(list(product(D,repeat=2)),repeat=2):
  if sum(a==b for a,b in zip(orig,twin))!=1:continue
  A,B=points(orig),points(twin)
  if bool(A)==bool(B):continue
  for xs in combinations(D,2):
   probes=set(xs)
   if not (A|B)&probes:continue
   for j in (0,1):
    o=axis(mode,l,h,list(orig),list(twin),j,list(xs));n+=1
    verify(mode,l,h,j,[decode(mode,l,h,v) for v in (orig,twin)],xs,o)
    for x in D:
     z=list(orig);t=list(twin);z[j]=x
     if orig[j]==twin[j]:t[j]=x
     C,E=points(z),points(t)
     k='control' if x==orig[j] else 'caught' if (bool(A),bool(B),A&probes,B&probes)!=(bool(C),bool(E),C&probes,E&probes) else 'original_delta' if A!=C else 'twin_only_delta' if B!=E else 'both_masked'
     assert [c for c,d in o['classes'].items() for u,v in d['cells'] if u<=x<=v]==[k]
print('signed-grid axes',n,'literal classifications',n*len(D))
