"""Different worked examples and displaced twin points.
Reuse pinned probes_limits3 checks, changing identification and adding full counts.
"""
from pathlib import Path
from hashlib import sha256
assert __debug__
p=Path('../tools/probes_limits3.py');raw=p.read_bytes()
assert sha256(raw).hexdigest()=='9625941d07c747645b8256b6cad6eef179f4b2a77fbe791e16096cb24791b84f'
s=raw.decode()
def change(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
change('assert len(pos)==int(bool(D))','assert (not pos and not D) or (D and 1<=len(pos)<=2)')
change('else 2*len(free)','else 2*len(free) if len(pos)==1 else 2')
change('assert t[0]==t[1]==x==pos[0] and set(possible)==free','''assert t[0]==t[1] and x in D and len(possible)>=1
  assert len(retained)>=1''')
change("  assert len(retained)==1", "  assert len(retained)>=1")
change('but do not preserve both stored witness tests.',"but the answer table differs. Stored witness tests preserved: {W<=delta(*other)}.")
change(' notes.append(dict(id=i,',''' # Label cardinalities without assuming that the twin changed a known side.
 variants=[];fixed=[]
 for j in (0,1):
  for v in range(l,h+1):
   if t[j]==v:continue
   z=list(t);z[j]=v;F=delta(*z)
   if bool(F)==bool(D) and x in (F^E) and F&probes.keys()==set(pos):
    variants.append(z)
    if W<=F:fixed.append(z)
 assert [a,b] in fixed
 counts['unknown_side_ambiguous']+=len(fixed)>1
 counts['known_side_ambiguous']+=len(retained)>1
 counts['worked_both_marked']+=len(pos)==2
 counts['distinct_supports_after_worked']+=1 if not D or len(pos)==2 else len(free)
 notes.append(dict(id=i,possible=possible,retained=retained,unknown_side=variants,unknown_side_w=fixed,''')
exec(compile(s,str(p)+'+limits4','exec'),{'__name__':'__main__'})
