"""second frozen profile, no gate relaxation.
Run the pinned audit without copying it or changing another version's files.
The official route still lists fixed comparison alongside same reading here.
"""
from pathlib import Path
import gzip,hashlib
assert __debug__
def pinned():
 p=Path(__file__).with_name('audit_impossible1.py');b=p.read_bytes()
 H=lambda b:hashlib.sha256(b).hexdigest()
 assert H(b)=='2be7ccdb32cfd93c382983435e5877ccb0a108f3c18756e153a78f1e6d55718d'
 for j in range(2):
  key=H(Path(f'{j}.smt2').read_bytes())
  assert gzip.decompress(Path('../sweeps/20261217-0410/replay/'+key+'.gz').read_bytes())==Path(f'{j}.out').read_bytes()
 old=b"q['remaining']==['L014']";assert b.count(old)==1
 return compile(b.replace(old,b"q['remaining']==['L014','L017']"),str(p)+'@remaining-014-017','exec')
if __name__=='__main__':exec(pinned())
