"""Mixed country, high-end inclusive singletons.
Build from pinned review_limits1; do not assume held cores irreducible.
"""
from pathlib import Path
from hashlib import sha256
import re
assert __debug__
p=Path("../tools/review_limits1.py"); raw=p.read_bytes()
assert sha256(raw).hexdigest()=="075cb0a59735e10e2b2518599c82695c6bcacdcf5db4ff69de97cb219de76594"
s=raw.decode(); actor=Path("reviewer").read_text().strip();assert re.fullmatch("proofimp-z3-[0-9]{8}-[0-9]{4}",actor)
def replace(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new)
replace("proofimp-z3-20261217-0135",actor)
replace("ask['doc']['cc']=='za'", "ask['doc']['cc'] and ask['second']['cc']")
replace("quality=q,cc='za'", "quality=q,cc=ask['doc']['cc'],second_cc=ask['second']['cc'],doc=ask['doc'],second=ask['second'],edition=ask['edition'],scope=ask['scope']")
replace("group=g,cc='za'", "group=g,cc=row['cc'],second_cc=row['second_cc']")
replace('l<a<h and l<c<h','l<a<=h and l<c<=h')
replace('for mask in range(16):','''sensitive=sum(1<<i for i,flag in enumerate([a>l,b<h,c>l,d<h]) if flag)
 for mask in range(16):''')
replace('(diff==None)==(mask==15)','(diff==None)==(mask&sensitive==sensitive)')
replace('(mask!=15 or value)','(diff is not None or value)')
replace('minimal_table_masks=[15]','minimal_table_masks=[sensitive]')
replace('interior endpoints','endpoints in box')
replace('other=(a,a,h,h)','edge=h if a<h else h-1;other=(a,a,edge,edge)')
replace('assert l<a<h','assert l<a<=h and h-l>=2')
replace('{a,h}', '{a,edge}')
replace('((h,h),)','((edge,edge),)')
replace('instead to {h}', 'instead to {edge}')
replace("lift['drop']==dict.fromkeys(slots,'sat') and ", '')
replace("assert all('1' in sensitivity['tests'][m]['outcomes'] for m in [3,12,7,11,13,14])", """assert all('1' in sensitivity['tests'][m]['outcomes'] for m in [3,12])
 drops={slot:('sat' if '1' in sensitivity['tests'][15^(1<<j)]['outcomes'] else 'unsat') for j,slot in enumerate(slots)}
 assert lift['drop']==drops""")
replace('Goal plus all four endpoint locks minimal for UNSAT on fixed domain.',"Fixed-box minimal UNSAT lock masks: '+str(r['minimal_hit_masks'])+'. Original core may contain redundant locks.")
replace('All endpoints needed for directed table. Minimal masks preserving hit: ',"Minimal directed table masks: '+str(bykey[key]['minimal_table_masks'])+'. Minimal masks preserving hit: ")
replace('ids==sorted(set(ids))','len(ids)==len(set(ids))')
exec(compile(s,str(p)+'+limits4','exec'),{'__name__':'__main__'})
