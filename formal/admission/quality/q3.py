"""Gate-private v3 reducer. Only the independent gate owner enrolls supplements."""
from q2 import assess2,POINTS as V2,SPECIAL
from review import read_review,req,EXTRA
VERSION='v3'
ANCHOR={'z3':'structure','lean':'kernel'}
WEIGHTS=dict(zip(EXTRA,(3,2)))
POINTS={k:{**p,ANCHOR[k]:p[ANCHOR[k]]-sum(WEIGHTS.values()),**WEIGHTS} for k,p in V2.items()}

def assess3(kind,verified,codes=(),*,packet=None):
    # Historical closed gate receipts retain their exact vetoes. No implicit quality credit.
    ext=read_review(kind=kind,**packet) if packet is not None else dict(qualities=(),failed=[],axes={})
    qs=ext['qualities'];x=assess2(kind,verified,codes,qualities=tuple(k for k in qs if k in SPECIAL))
    bad=sorted(set(x['failed'])|set(ext['failed']));p=x['points'].copy();a=ANCHOR[kind]
    if set(qs)&set(EXTRA):req(p[a] and not bad)
    if p[a]:p[a]=POINTS[kind][a]
    p.update({k:w if k in qs else 0 for k,w in WEIGHTS.items()})
    q=0 if bad else sum(p.values());req(q<=x['q']<=x['v1_q'])
    return dict(q=q,failed=bad,points=p,version=VERSION,excellent=not bad and q>=80,
                v1_q=x['v1_q'],v2_q=x['q'],review_sha=packet['pin'] if packet is not None else None)

def sealed3(kind,v1):
    """Convert an already authenticated exact v1 gate result. No added credit or decisions.
    Gate-private only. Do not use to omit any known objections/angle packets.
    """
    from q import POINTS as P1
    req(kind in P1 and type(v1)==dict and set(v1)=={'q','version','points','failed','excellent'})
    p=v1['points'];bad=v1['failed'];total=v1['q']
    req(v1['version']=='v1' and type(p)==dict and set(p)==set(P1[kind]))
    req(type(bad)==list and all(type(x)==str and x for x in bad) and sorted(set(bad))==bad)
    req(all(type(w)==int and w in (0,P1[kind][k]) for k,w in p.items()))
    req(type(total)==int and total==(0 if bad else sum(p.values())))
    req(v1['excellent'] is (not bad and total>=80))
    def split(weights):return {k:int(bool(p.get(k)))*w for k,w in weights[kind].items()}
    v2=0 if bad else sum(split(V2).values());parts=split(POINTS);q=0 if bad else sum(parts.values())
    req(q<=v2<=total)
    return dict(q=q,failed=bad.copy(),points=parts,version=VERSION,excellent=not bad and q>=80,
                v1_q=total,v2_q=v2,review_sha=None)
