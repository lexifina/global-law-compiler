from frame import *
from challenge_eu import pairs
import test_t as t
for z in t.pairs:
 assert all(pre(j.pa.array(z),'article'))
for n,s in enumerate(['save','transitional','continue','fermo','überGANG','onverminderd']):
 if temporal.excepted.search(s):assert pre(j.pa.array([s]),'reservations')[0]
for x in pairs():
 for v in x:
  if type(v)==str and eu.citation.search(v):assert pre(j.pa.array([v]),'EU')[0]
print('gates valid; exclusions literal smoke only')
