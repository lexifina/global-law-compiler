# proof-id: pf-a2ce7cc5de5e
# Independent first-event test: enumerate ordered appointment slates by basis.
from itertools import product
slates = [''.join(word)+head for k in range(11)
          for word in product('CG', repeat=k) for head in ('','H') if k or head]
assert len(slates)==4093

def test(label, expected, *, odd=True, half='exact', prior=False, act=3,
         need_head=False, require_full=False, effective=True):
    def legal(w, ready):
        if 'H' in w and not ready: return False
        if require_full and ('H' not in w or len(w)<3): return False
        if odd and len(w) not in (1,3,5,7,9,11): return False
        gap=w.count('C')-w.count('G')
        return {'exact':gap==0,'seats':abs(gap)<=1,'floor':gap>=0}[half]
    first=[w for w in slates if legal(w,prior)]
    # All seated members attend and support one candidate. End at strict roster.
    path=None
    for w in first:
        if not effective: continue
        if 'H' not in w and (need_head or len(w)<act): continue
        n=max(w.count('C'),w.count('G'),1)
        if n>5: continue
        last=w+'C'*(n-w.count('C'))+'G'*(n-w.count('G'))+('' if 'H' in w else 'H')
        assert legal(last,True) and len(last)>=3 and 'C' in last
        path=w if w==last else w+' -> recommend -> '+last
        break
    print(f'{label}: {len(first)} first slates; full={path or "none"}')
    assert bool(path)==expected
    if odd and half=='exact' and not prior: assert not first

test('ordinary',False)
test('one member may act; single adjudicator consent',False,act=1)
test('require whole board',False,require_full=True)
test('mandamus or fresh nominations only',False)
test('stored recommendation',True,prior=True,require_full=True)
test('external substitute / effective waiver',True,prior=True,require_full=True)
test('recommendation by prospective members deemed valid',True,prior=True,require_full=True)
test('odd as completed composition',True,odd=False)
test('necessary powers permit even interim slate',True,odd=False)
test('agreement overrides interim parity',True,odd=False)
test('court validates even intake',True,odd=False)
test('conditional papers but no incumbency',False,odd=False,effective=False)
test('interim even but presiding Chair essential',False,odd=False,need_head=True)
test('reserved seats',True,half='seats')
test('at least half',True,half='floor')
test('both composition rules deferred',True,odd=False,half='seats')
