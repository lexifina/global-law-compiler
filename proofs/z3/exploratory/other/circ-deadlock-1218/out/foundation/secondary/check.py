# proof-id: pf-e4ebcecf1b6f
"""Separate finite workflow. Fully cooperative, all eligible votes yes."""
from collections import deque

# sitting directors, A members, B members, meeting, B enfranchised, approved accounts
def search(mode, floor=20):
    root = (0, 0, 20, False, False, False)
    todo = deque([root]); paths = {root: []}
    result = None
    while todo:
        s = todo.popleft()
        d, a, b, meeting, franchise, signed = s
        votes = a + (b if franchise else 0)
        def add(label, t):
            if t not in paths:
                paths[t] = paths[s]+[label]; todo.append(t)
        if mode == "173 exemption":
            assert d == a == 0 and not franchise and not signed
            # no approval, but assume the circulation restriction fully lifted
            if result is None: result = paths[s]+["circulate exempt"]
        if signed and result is None: result = paths[s]
        if b > floor: add('leave', (d,a,b-1,False,franchise,signed))
        if a+b and (votes or mode != 'deny quorum'):
            add('meet', (d,a,b,True,franchise,signed))
        if d >= 2: add('approve/sign', (d,a,b,meeting,franchise,True))
        # 170: hypothesize a signed instrument and effective transfer of admission
        soliciting = mode != '170 changed status'
        outsider = mode == '170 outsider'
        agreement = a+b > 0 and (not soliciting or outsider)
        declaration = a+b == 1 and mode == '170 sole'
        if not a and (d >= 2 or agreement or declaration or mode in {
                'delegated admission','empty board writing','253 issue','216 arrangement'}):
            add('admit', (d,1,b,False,franchise,signed))
        # Proposed B enfranchisement. Assume proper notice, all vote yes,
        # B votes on this question, filing and certificate if approved.
        proposer = d or votes or mode in {'proposal only','effective amendment'}
        a_required = mode != 'effective amendment'
        classes_ok = 3*b >= 2*b and b > 0 and (not a_required or a > 0)
        amendment = meeting and proposer and classes_ok and 3*(a+b) >= 2*(a+b)
        if b and (mode in {'154 populated','IA majority'} or amendment):
            add('B vote enabled', (d,a,b,False,True,signed))
        def seat(label): add(label, (3,a,b,False,franchise,signed))
        cast = votes
        if not franchise and mode in {'168 confers vote','IA31 election power'}:
            cast += b  # special election only, never counts for written resolution
        if meeting and (2*cast > cast or (b and mode == 'consensus')):
            seat('elect')
        if votes > 0 or mode == 'empty member writing': seat('written election')
        if d >= 2: seat('co-opt')
        if not d and (not (a+b) or (mode == '132 voters only' and not votes)):
            seat('132 order')
        if not d and mode in {'224/253 appointment','259 appointment','169 appointment',
                               '130 expanded management','139 validated slate'}:
            seat('external slate')
    if result is None:
        assert all(not (d or a or f or signed) for d,a,b,m,f,signed in paths)
    desc = 'blocked' if result is None else ' > '.join(result).replace('leave > '*20,'20 exits > ').replace('leave > '*19,'19 exits > ')
    print(mode, 'minB='+str(floor), len(paths), desc)
    return result is not None

if not __debug__: raise RuntimeError('assertions required')
assert not search('ordinary')
assert not search('ordinary',1)
assert not search('deny quorum',1)
assert not search('waive quorum',1)
assert not search('proposal only')
assert not search('170 sole')
assert search('170 sole',1)
assert search('ordinary',0)
for route in ('132 voters only','154 populated','IA majority','168 confers vote',
              'consensus','effective amendment','delegated admission','170 outsider',
              '170 changed status','IA31 election power',
              'empty board writing','empty member writing','130 expanded management',
              '139 validated slate','224/253 appointment','253 issue','259 appointment',
              '169 appointment','216 arrangement'):
    assert search(route)
assert search("173 exemption")
