"""Reuse pinned limits2 with endpoint-aware mask analysis.
Preconditions: A interior, B anywhere in closed domain. Original interval locks over Z.
"""
from hashlib import sha256
from pathlib import Path
import re
assert __debug__
p=Path('../tools/review_limits1.py');src=p.read_bytes()
assert sha256(src).hexdigest()=='075cb0a59735e10e2b2518599c82695c6bcacdcf5db4ff69de97cb219de76594'
s=src.decode();actor=Path('reviewer').read_text().strip();assert re.fullmatch('proofimp-z3-[0-9]{8}-[0-9]{4}',actor)
def replace(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new)
replace('proofimp-z3-20261217-0135',actor)
replace('l<a<h and l<c<h','l<a<h and l<=c<=h')
replace('assert l not in points(r)','assert h not in points(r) or l not in points(r)')
replace('assert directed(l,l,*z)==((),())','miss=next(u for u in (l,h) if u not in points(r));assert directed(miss,miss,*z)==((),())')
replace('opposite=l','opposite=miss')
replace('interior endpoints','endpoints in the box')
# For a mark u, releasing start can change its clip iff u>l; analogously end iff u<h.
# If both released, either can move; varying exactly one side always alters directed XOR.
replace('for mask in range(16):','''sensitive=sum(1<<i for i,flag in enumerate([a>l,b<h,c>l,d<h]) if flag)
 for mask in range(16):''')
replace('(diff==None)==(mask==15)','(diff==None)==(mask&sensitive==sensitive)')
replace('minimal_table_masks=[15]','minimal_table_masks=[sensitive]')
replace('All endpoints needed for directed table. Minimal masks preserving hit: ',"Minimal table masks: '+str(bykey[key]['minimal_table_masks'])+'. Minimal masks preserving hit: ")
exec(compile(s,str(p)+'+limits3','exec'),{'__name__':'__main__'})
