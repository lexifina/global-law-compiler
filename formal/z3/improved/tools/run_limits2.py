"""Versioned driver for review_limits1.py, keeping the original immutable."""
from pathlib import Path
from hashlib import sha256
import re
assert __debug__
p=Path('../tools/review_limits1.py');src=p.read_bytes()
assert sha256(src).hexdigest()=='075cb0a59735e10e2b2518599c82695c6bcacdcf5db4ff69de97cb219de76594'
actor=Path('reviewer').read_bytes().strip();assert re.fullmatch(rb'proofimp-z3-[0-9]{8}-[0-9]{4}',actor)
marker=b'proofimp-z3-20261217-0135';assert src.count(marker)==1
exec(compile(src.replace(marker,actor),str(p),'exec'),{'__name__':'__main__'})
