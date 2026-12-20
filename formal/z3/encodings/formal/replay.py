"""Independent concrete evaluator, including negative answers via change intervals. No Z3."""


def deadline(c):
    # Last admissible integer hour including exact hourly deadline, excluding midnight after last day.
    start=c['start']
    if c['period']=='day':
        midnight = start - start%24
        days=c['amount'] + (0 if c['include_first'] else 1)
        end=midnight+days*24-1
    else:
        end=start+c['amount']
    return end+c['excluded_hours']


def point(t,r,x):
    def inside(ab): return ab[0]<=x<=ab[1]
    def any_of(rows): return any(map(inside,rows))
    p={}
    if t in ('bands','impossible'):
        flags=[inside(row) for row in r['rows']]
        p.update({f'branch:{i}':v for i,v in enumerate(flags)})
        if t=='bands':
            p['gap']=not any(flags); p['overlap']=sum(flags)>1
            p['hit']=sum(flags)!=1
        else:
            p['eligible']=all(flags); p['hit']=False in flags
    elif t in ('limits','countries','clocks'):
        for key in ('a','b'):
            row=r[key]
            p['branch:'+key]=(row['start']<=x<=deadline(row) if t=='clocks' else any_of(row))
        a,b=p.values()
        if t!='clocks':
            for side in ('a','b'):
                for j,cell in enumerate(r[side]): p[f'branch:{side}:{j}']=inside(cell)
        p.update(a_only=a and not b,b_only=b and not a,both=a and b,neither=not(a or b))
        mode=r.get('mode','either')
        p['hit']={'same':a==b,'either':a!=b,**p}[mode]
    elif t=='outcomes':
        matches=[]
        for i,row in enumerate(r['rows']):
            p[f'branch:{i}']=inside(row['when'])
            if p[f'branch:{i}']: matches.append(row)
        winners=[]
        for row in matches:
            if any(other['rank']>row['rank'] for other in matches): continue
            winners.append(row)
        for i,row in enumerate(r['rows']): p[f'win:{i}']=row in winners
        p['silent']=not matches
        p['hit']=len(set(row['answer'] for row in winners))>1
    elif t=='power':
        active=set(); grants=set()
        for k,s in (('acts',active),('grants',grants)):
            for i,row in enumerate(r[k]):
                p[f'branch:{k}:{i}']=inside(row['when'])
                if inside(row['when']): s.add(row['actor'])
        p['silent']=not active; p['hit']=bool(active-grants)
    elif t=='circle':
        total=0
        for start in (True,False):
            v=start
            for i,step in enumerate(r['steps']):
                for k in ('yes','no'):
                    for j,cell in enumerate(step[k]): p[f'branch:{i}:{k}:{j}']=inside(cell)
                p[f'fallback:{i}']=not any_of(step['yes']+step['no'])
                if any_of(step['yes']): v=True
                elif any_of(step['no']): v=False
                elif step['otherwise']=='invert': v=not v
            if v==start: total+=1
        p['none']=total==0; p['multiple']=total==2; p['hit']=total!=1
        p['unique']=total==1
    else:
        for i,row in enumerate(r['entries']):
            p[f'branch:{i}']=inside(row['when'])
            if inside(row['when']): node=row['to']
        seen=set()
        while node in r['nodes'] and node not in seen:
            seen.add(node); node=r['nodes'][node]
        for k in r['nodes']: p['branch:node:'+k]=k in seen
        p.update(live=node=='live',dead=node=='dead',cycle=node in seen,unknown=node=='unknown')
        p['hit']=p['cycle'] or p['dead']
    return p


def replay(t,r,domain):
    """Every atom is constant between successive starts and first-excluded points."""
    lo,hi=domain
    cuts={lo,hi+1}
    def visit(o):
        if isinstance(o,dict):
            if t=='clocks' and 'excluded_hours' in o: cuts.update([o['start'],deadline(o)+1])
            for k,v in o.items():
                if k!='rank': visit(v)
        elif isinstance(o,list):
            if len(o)==2 and type(o[0]) is int: cuts.update([o[0],o[1]+1])
            else:
                for v in o: visit(v)
    visit(r)
    marks=sorted(i for i in cuts if lo<=i<=hi+1)
    ranges={}
    for a,b in zip(marks,marks[1:]):
        for k,on in point(t,r,a).items():
            out=ranges.setdefault(k,[])
            if on:
                if out and out[-1][1]==a-1: out[-1][1]=b-1
                else: out.append([a,b-1])
    return ranges,sorted({x for m in marks for x in (m-2,m-1,m,m+1) if lo<=x<=hi})


def pretty(rs):
    return ', '.join(str(a) if a==b else f'{a} through {b}' for a,b in rs) or 'none'


def readback(q,ranges):
    t=q['template']; r=q['rules']; a,b=q['domain']
    def clean(s): return ' '.join(s.replace('.',';').replace('!',';').replace('?',';').rstrip(';').split())
    scope=clean(q['scope'])
    def show(k): return pretty(ranges[k])
    label={'bands':'Cases with zero or multiple rows','limits':{'either':'Cases accepted on only one side','a_only':'Cases accepted only by A','b_only':'Cases accepted only by B'}.get(r.get('mode')),
           'countries':{'both':'Cases claimed by both','neither':'Cases claimed by neither','same':'Cases claimed by both or neither'}.get(r.get('mode')),
           'impossible':'Cases failing at least one requirement (impossible only if nobody meets them all)',
           'outcomes':'Cases with different top-ranked answers','clocks':'Cases on time under just one clock',
           'power':'Cases with an actor lacking a listed grant','circle':'Cases without exactly one consistent answer',
           'chain':'Cases ending in a dead target or a loop'}[t]
    unset={'silent','unknown'} & ranges.keys()
    off=[]; start=a
    for low,high in sorted(ranges['hit']+sum((ranges[k] for k in unset),[])):
        if low>start: off.append([start,low-1])
        start=high+1
    if start<=b: off.append([start,b])
    extra=''
    if 'a_only' in ranges: extra=f"; A alone: {show('a_only')}; B alone: {show('b_only')}; both: {show('both')}; neither: {show('neither')}"
    if t=='clocks':
        for k in ('a','b'):
            c=r[k]; count=('count' if c['include_first'] else 'skip')+' first day' if c['period']=='day' else 'elapsed'
            extra+=f"; {k.upper()} starts at {c['start']}, {c['amount']} {c['period']}(s), {count}, plus {c['excluded_hours']} excluded hours through {deadline(c)}"
    if 'order' in r:
        extra='; priority: '+(' then '.join(r['order']) or 'none')
        for i,row in enumerate(r['rows']): extra+=f"; {clean(row['answer'])} (row {i}) prevails at: {show('win:'+str(i))}"
    if t=='power':
        for k in ('acts','grants'):
            for i,e in enumerate(r[k]):
                verb='proposes' if k=='acts' else 'has a grant'
                extra+=f"; {clean(e['actor'])} {verb} at: {show('branch:'+k+':'+str(i))}"
    if t=='chain': extra=f"; dead: {show('dead')}; looping: {show('cycle')}"
    if t=='impossible': extra=f"; eligible: {show('eligible')}"
    if t in ('impossible','bands'):
        for i,_ in enumerate(r['rows']): extra+=f"; row {i} applies at: {show('branch:'+str(i))}"
    if 'gap' in ranges: extra=f"; uncovered: {show('gap')}; multiple: {show('overlap')}"
    if 'none' in ranges: extra=f"; no solution: {show('none')}; two solutions: {show('multiple')}"
    silent='; '.join(f'{k}: {show(k)}' for k in sorted(unset)) or 'no further cases left undecided inside this model'
    return (f"{label} in {scope} ({clean(q['unit'])}): {show('hit')}{extra}. "
            f"Other decided cases: {pretty(off)}; {silent}; the test is silent outside {a} through {b} or beyond that scope.")
