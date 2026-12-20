"""proofimp-z3-20261217-1740. Pinned profile variants."""
from pathlib import Path
import sys,os,hashlib
assert __debug__
name=sys.argv.pop(1)
expected={'check':'faa6b5529ec2a77623ab8910901d684df1a8b669acadf5262864b0c38c51df48','paired':'2687d6bde0ad8eed6031a0ece8c0cb367a6f5226652116324c09c5e23faa7b4a'}
f=Path('../tools/'+name+'_union1.py');s=f.read_bytes();assert hashlib.sha256(s).hexdigest()==expected[name];s=s.decode()
def patch(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
if name=='check':
 patch('==271','==52')
 patch('assert bool(ref)!=bool(tref)','assert ref!=tref and (bool(ref)==bool(tref))==(m=="either")')
 patch("([t['a'],t['b']] if ref else [A,B])","([A,A] if m=='either' else ([t['a'],t['b']] if ref else [A,B]))")
else:
 patch('20261217-0345','20261217-1740');patch('17120345','17121740');patch('bool(orig)!=bool(alt)','orig!=alt')
 patch('271*6','52*6');patch("'new':271,'bits':1084","'new':52,'bits':208")
 patch('caeecc40a4176a08ace02c4bb3fb2c92f637f85565164697a7e1e81dad102737','7e57927e1fbef72f6fc6031850e5e4bd7f0760401adb00c5fac848da8a85b4e4')
 s=s.replace('opposite','historical').replace('Opposite','Historical');os.chdir('paired')
exec(compile(s,str(f)+'+mixed','exec'))
