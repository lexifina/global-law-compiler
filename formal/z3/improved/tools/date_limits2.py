"""Include ordinary and leap Februaries in calendar replay.
No text provenance. Reuse original neighbor month / source-join controls without changing them.
"""
import hashlib
from pathlib import Path
assert __debug__
p=Path('../tools/date_limits1.py');b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='f83b0daf606740c2320e70ddb8b1343ab46dae66496d4a2b40dbc880f6f7af00'
old='and h in (30,31)';assert b.decode().count(old)==1
new='''and h in (28,29,30,31)
 if m==2:
  assert h==28+int(y%4==0 and (y%100!=0 or y%400==0))
  cnt['feb_'+str(h)]+=1'''
exec(compile(b.decode().replace(old,new),str(p)+'+feb','exec'),{'__name__':'__main__'})
