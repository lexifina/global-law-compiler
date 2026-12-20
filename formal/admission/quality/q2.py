"""v2 delta for independent, pinned audit results only. Not a producer API."""
import hashlib
from pathlib import Path
from q import assess, POINTS as V1
VERSION='v2'
ANCHOR={'z3':'search','lean':'general'}
SPECIAL={'modularize':4,'memoize':3,'program':3}
POINTS={kind:{**parts,ANCHOR[kind]:parts[ANCHOR[kind]]-sum(SPECIAL.values()),**SPECIAL}
        for kind,parts in V1.items()}
V1PIN='269f2835f67b8c3e16dd03dcd2ada5ed3cbae15bb4309ee08c053d548848f608'
if hashlib.sha256(Path(__file__).with_name('q.py').read_bytes()).hexdigest()!=V1PIN:
    raise RuntimeError('unrecognized gate reducer')

def assess2(kind,verified,codes=(),*,qualities=()):
    """Gate-private clearances only. Keep v1 vetoes. No admissions from caller flags."""
    if (type(qualities)!=tuple or not all(type(x)==str for x in qualities) or
        len(qualities)!=len(set(qualities)) or not set(qualities)<=SPECIAL.keys()):
        raise ValueError('invalid audit qualities')
    prior=assess(kind,verified,codes)
    points=prior['points'].copy();anchor=ANCHOR[kind]
    if qualities and (not points[anchor] or prior['failed']):
        raise ValueError('no eligible proof of reuse')
    if points[anchor]:points[anchor]=POINTS[kind][anchor]
    points.update({p:w if p in qualities else 0 for p,w in SPECIAL.items()})
    bad=prior['failed'];q=0 if bad else sum(points.values())
    if q>prior['q']:raise RuntimeError('unbacked increase')
    return dict(q=q,failed=bad,points=points,version=VERSION,excellent=not bad and q>=80,v1_q=prior['q'])
