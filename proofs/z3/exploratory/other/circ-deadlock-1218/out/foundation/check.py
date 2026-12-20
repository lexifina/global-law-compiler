# proof-id: pf-a36c78b5e781
# Independent forward search over subsets of completed events (no Lean input).
from collections import deque

def successors(s,rule):
    people=s & {'chair','D1','D2','president'}
    n=len(people)
    # all present, qualified and voting. Even grant quorum at zero.
    vote=n>0 and 'chair' in people
    normal=vote and 2*int('chair' in people)<=n
    if rule=='conference': vote=n>0
    if rule=='3 required': vote=vote and n>=3; normal=normal and n>=3
    if rule=='no exception': vote=normal
    yield 'invite'
    yield 'province+public'
    yield 'competition'
    if rule=='meeting': yield 'court-meeting'
    if rule=='members': yield 'member-resolution'
    if rule=='dissolve': yield 'petition' # termination cannot restore the Board
    if rule=='acting only': yield 'acting'
    if rule=='deputy minister': yield 'deputy'
    if rule=='early': yield 'recommend'
    if rule in ('prior','excuse','necessary powers','3 required','no exception'): yield 'consult'
    if 'invite' in s and (n or rule in ('notice','authorized voice','former board')): yield 'consult'
    if 'consult' in s: yield 'recommend'
    if {'consult','recommend'}<=s or rule in ('court installs','independent chair','holdover','acting appointment'): yield 'chair'
    if rule=='acting seat': yield 'president'
    if (vote or rule=='officer delegation') and 'province+public' in s:
        yield 'D1'
        if 'D1' in s: yield 'D2'
    if normal and 'competition' in s and 'D2' in s: yield 'president'
    if normal and n>=3 and 'D2' in s and 'president' in s: yield 'audit'

def check(rule,seed,full):
    q=deque([(frozenset(),[])])
    seen=set(); paths={}
    while q:
        s,p=q.popleft()
        if s in seen: continue
        seen.add(s)
        if s & {'chair','D1','D2','president'}: paths.setdefault('first',p)
        if {'chair','president','audit'}<=s: paths.setdefault('done',p)
        for event in successors(s,rule):
            if event not in s: q.append((s|{event},p+[event]))
    assert ('first' in paths,'done' in paths)==(seed,full), (rule,paths)
    print(rule,len(seen),' > '.join(paths.get('done',paths.get('first',['blocked']))))

for r in ['ordinary','early','meeting','members','dissolve','acting only','deputy minister','conference']:
    check(r,False,False)
for r in ['prior','excuse','necessary powers','notice','authorized voice','former board','court installs',
          'independent chair','holdover','acting appointment','acting seat','officer delegation']:
    check(r,True,True)
for r in ['3 required','no exception']: check(r,True,False)
