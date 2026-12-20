"""Proof-audit internal reducer v1. NO caller-submitted evidence. See ../STANDARD.md."""
VERSION='v1'
STRENGTHS=('search','consistency','cycles','population','optimisation','time','equivalence')
BASE='L001 L002 L005 L006 L012 L015 L016 witness fault audit unique'.split()
EXTRA=dict(z3=['search'],lean='L003 L004 no_sorry axioms no_native substantive'.split())
POINTS=dict(z3=dict(search=25,binding=25,structure=15,twins=15,replay=10,used=10),
            lean=dict(general=25,faithful=25,necessary=15,witness=10,runs=15,kernel=10))
KNOWN={f'L{i:03}'for i in range(1,20)}
DENY=set('L001 L002 L003 L004 L005 L006 L009 L012 L015 L016 L019'.split())

def assess(kind,verified,codes=()):
    """Only call with private checks computed by the gate. Missing/unknown fails shut."""
    if kind not in POINTS or type(verified)!=dict or type(codes) not in (tuple,list,set,frozenset):
        raise ValueError('kind/checks/codes')
    checks=set(BASE+EXTRA[kind])|set(POINTS[kind]); unresolved=set(codes)
    if any(type(k)!=str for k in unresolved) or not unresolved<=KNOWN:raise ValueError('unknown code')
    if not set(verified)<=checks|({'strength'} if kind=='z3' else set()):raise ValueError('unknown key')
    if any(type(v)!=bool for k,v in verified.items() if k!='strength'):raise ValueError('expected bool')
    if kind=='z3' and type(verified.get('strength',''))!=str:raise ValueError('strength')
    bad=DENY & unresolved
    bad.update(k for k in BASE+EXTRA[kind] if verified.get(k) is not True)
    if kind=='z3':
        if verified.get('strength') not in STRENGTHS:bad.add('strength')
        if 'L017' in unresolved:bad.update(('search','L017'))
    # No positive hostile receipt can override an open review flag.
    if unresolved:bad.add('audit')
    points={k:w if verified.get(k) is True and k not in bad else 0 for k,w in POINTS[kind].items()}
    if kind=='z3':
        if 'strength' in bad:points['search']=0
        if {'L008','L014','L018'}&unresolved:points['binding']=0
        if 'fault' in bad:points['twins']=0
    else:
        if {'no_sorry','axioms','no_native'}&bad:points['kernel']=0
        if 'unique' in bad:points['general']=0
    q=0 if bad else sum(points.values())
    return dict(q=q,failed=sorted(bad),points=points,version=VERSION,excellent=not bad and q>=80)
