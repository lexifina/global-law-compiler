"""Closed proof language. A candidate supplies typed data, never Lean source."""
import datetime,subprocess,time
LEAN_COMMIT='eb6cafb7290e8bd5f2937522d8d804f58f02bafc'
from pathlib import Path
from .schema import (ROOT,keys,integer,seq,text,doc,require,seal,verify,canonical,loads)


def nat(n):
    require(0<=integer(n)<=10**12,'natural expected (at most 10^12)')
    return str(n)


def boolean(b):
    require(type(b) is bool,'expected Boolean')
    return str(b).lower()


def nums(xs): return '['+', '.join(map(nat,xs))+']'


def statement(d):
    """Return Lean expression and Python result. No shared date/band calculation."""
    keys(d,'test data expected')
    t=d['test']; data=d['data']; e=boolean(d['expected'])
    if t=='calendar' or t=='weekday':
        n=3 if t=='calendar' else 4
        arg=' '.join(map(nat,seq(data,n,n)))
        require(data[0]<=9999,'Python supports years through 9999')
        expr=('valid ' if n==3 else 'matchesDay ')+arg
        try:
            day=datetime.date(*data[:3]); result=n==3 or day.weekday()==data[-1]
        except (ValueError,OverflowError): result=False
    elif t=='bands':
        pieces=[]
        for pair in seq(data,1,32):
            l,h=seq(pair,2,2)
            pieces.append('⟨'+nat(l)+', '+('none' if h is None else 'some '+nat(h))+'⟩')
            require(h is None or l<h,'empty half-open row')
        expr='check ['+', '.join(pieces)+']'
        rows=sorted(data,key=lambda x:x[0])
        result=rows[0][0]==0 and rows[-1][1] is None and all(a[1]==b[0] for a,b in zip(rows,rows[1:]))
    elif t=='reference':
        keys(data,'tree targets'); live={}; tree=None
        for item in seq(data['tree'],1,64):
            i,b=seq(item,2,2); leaf=f'(Tree.leaf {nat(i)} {boolean(b)})'
            require(i not in live,'ambiguous id'); live[i]=b
            tree=f'(Tree.fork {tree} {leaf})' if tree else leaf
        arg=nums(seq(data['targets']))
        require(set(data['targets'])<=live.keys(),'incomplete target index')
        expr=f'resolves {tree} {arg}'
        result=all(live[n] for n in data['targets'])
    elif t=='numbering':
        a,xs=seq(data,2,2); expr=f'numbered {nat(a)} {nums(seq(xs))}'
        result=xs==list(range(a,a+len(xs)))
    elif t=='circle':
        f,g=seq(data,2,2)
        expr=f'fixedCount (fun b : Bool => if b then {boolean(g)} else {boolean(f)}) == 1'
        result=sum(i==v for i,v in enumerate(data))==1
    elif t=='majority':
        v,total,s=seq(data,3,3); expr=f'majority {nat(v)} {nat(total)} {boolean(s)}'
        require(v<=total and total>0,'infeasible vote')
        result=2*v>total if s else 2*v>=total
    else: raise ValueError('unknown proof test')
    # Give both a computational certificate AND its mathematical meaning, via the proved equivalences.
    if t in ('calendar','weekday'):
        y,m,d=map(nat,data[:3]); good=f'0 < {y} ∧ 1 ≤ {m} ∧ {m} ≤ 12 ∧ 1 ≤ {d} ∧ {d} ≤ lengthOf {y} {m}'
        if t=='weekday': good=f'({good}) ∧ (byYears ({y}-1) + start {y} {m} + {d} - 1) % 7 = {nat(data[3])}'
        via=t+' '+arg
    elif t=='bands':
        bs=expr[len('check '):]; via=f'exactCover {bs}'
        good=f'∀ x, count {bs} x = 1'
    elif t=='reference':
        via=f'resolveAll {tree} {arg}'; good=f'∀ n ∈ {arg}, Has n {tree}'
    elif t=='numbering':
        via=f'consecutive {a} {nums(xs)}'; good=f'∀ i b, ({nums(xs)} : List Nat)[i]? = some b → b = {a} + i'
    elif t=='circle':
        fn=expr[len('fixedCount '):-len(' == 1')]
        via=f'Iff.trans beq_iff_eq (oneFixed {fn})'; good=f'∃ x, {fn} x = x ∧ ∀ y, {fn} y = y → y = x'
    else:
        via=f'overOthers {v} {total} {boolean(s)} (by decide)'
        good=f'if {boolean(s)} then {v} > {total}-{v} else {v} ≥ {total}-{v}'
    return f'({expr}) = {e}',result,(good if e=='true' else f'¬ ({good})'),via


def proof_lock(q):
    q=loads(canonical(q))
    keys(q,'doc second law edition unit scope hit claim decided')
    doc(q['doc'])
    if q['second'] is not None: doc(q['second'])
    for k in ('law','edition','unit','scope','hit'): text(q[k])
    claim=q['claim']; statement(claim); seen=set()
    for ctrl in seq(q['decided'],2,16):
        keys(ctrl,'case basis'); text(ctrl['basis']); case=ctrl['case']; statement(case)
        key=canonical(case['data'])
        require(case['test']==claim['test'] and key not in seen,'need distinct controls of same type')
        seen.add(key)
    # Freeze ALL statements before accepting a candidate. Validate against the
    # closed compiler on read too: a recomputed receipt alone is not trusted code.
    statements=[]
    for case in [claim]+[ctrl['case'] for ctrl in q['decided']]:
        asked,_,meaning,_=statement(case)
        neg,_,negmeaning,_=statement(dict(case,expected=not case['expected']))
        statements.append(dict(asked=asked,meaning=meaning,opposite=neg,opposite_meaning=negmeaning))
    return seal(q,'lean',statements)


def describe(q,actual):
    t=q['claim']['test']; data=q['claim']['data']
    description={
       'calendar':'the date is valid on the proleptic Gregorian calendar',
       'weekday':'the date is valid and has the specified weekday (Monday zero)',
       'bands':'every nonnegative integer is covered by exactly one row, upper ends excluded',
       'numbering':'the labels are consecutive from the specified start, without exceptions',
       'reference':'every requested identifier has a live leaf in the supplied index',
       'circle':'exactly one Boolean answer survives the return rule',
       'majority':'the votes meet the stated majority test (true means strictly more than half)'}[t]
    return (f"For {canonical(data)} the test whether {description} returns {str(actual).lower()}. "
            f"The opposite answer is rejected for this input only; other rules and the accuracy or completeness of the transcription are outside the proof.")


def prove(record,candidate=None,pin=None,seconds=40):
    require(type(seconds) in (int,float) and 0<seconds<=300,'timeout seconds')
    start=time.perf_counter(); q=verify(record,'lean',pin); fresh=proof_lock(q)
    require(fresh['statements']==record['statements'],'statement compiler mismatch')
    candidates=[candidate if candidate is not None else q['claim']]+[c['case'] for c in q['decided']]
    lines=['import Lean', (ROOT/'Core.lean').read_text(), 'set_option maxRecDepth 8192',
           'set_option maxHeartbeats 4000000','open Lean Elab Command']
    replay=[]
    for i,d in enumerate(candidates):
        fixed=fresh['statements'][i]
        asked=fixed['asked']; offered,ans,_,_=statement(d)
        # If Python predicts a refutation require Lean to prove the opposite value,
        # never infer refutation from a failing proof, diagnostic text, or timeout.
        opposite=ans!=d['expected']
        locked=fixed['opposite' if opposite else 'asked']
        meaning=fixed['opposite_meaning' if opposite else 'meaning']
        proposed,_,claim,via=statement(dict(d,expected=ans))
        proof=f'exact ({via}).mp submitted{i}' if ans else f"""intro ok
  have bad := ({via}).mpr ok
  rw [submitted{i}] at bad
  contradiction"""
        replay.append(dict(actual=ans,expected=d['expected'],statement=asked,certificate=claim))
        # Do not compare by defeq: two unrelated closed computations can reduce identically.
        lines.append(f'''def asked{i} : Prop := {asked}
def offered{i} : Prop := {offered}
def target{i} : Prop := {locked}
theorem submitted{i} : {proposed} := by decide
def meaning{i} : Prop := {meaning}
theorem certified{i} : {claim} := by
  {proof}
#print axioms certified{i}
run_elab do
  let .defnInfo asked ← getConstInfo ``asked{i} | throwError "missing question"
  let .defnInfo offered ← getConstInfo ``offered{i} | throwError "missing candidate"
  unless asked.value == offered.value do throwError "locked expression differs"
  let .defnInfo goal ← getConstInfo ``target{i} | throwError "missing lock"
  let th ← getConstInfo ``submitted{i}
  let .defnInfo meaning ← getConstInfo ``meaning{i} | throwError "missing meaning"
  let cert ← getConstInfo ``certified{i}
  unless goal.value == th.type && meaning.value == cert.type do throwError "locked expression differs"
''')
    result=dict(id=record['id'],receipt=record['receipt'],replay=replay,status='unknown',
                doc=q['doc'],second=q['second'])
    try:
        lean=['nice',str(Path.home()/'.elan/bin/lean')]
        version=subprocess.run(lean+['--version'],capture_output=True,text=True,timeout=seconds,cwd=ROOT)
        result['lean']=version.stdout.strip()
        require(version.returncode==0 and LEAN_COMMIT in version.stdout,'wrong Lean version')
        run=subprocess.run(lean+['-j','2','--stdin'],
             input='\n'.join(lines),capture_output=True,text=True,timeout=seconds,cwd=ROOT)
        msg=run.stdout+run.stderr
        result.update(output=msg[:4096],exit=run.returncode)
        if 'locked expression differs' in msg: result['status']='refused'
        elif run.returncode==0 and 'warning:' not in msg and 'sorryAx' not in msg:
            if not all(k['actual']==k['expected'] for k in replay[1:]):
                result.update(status='review',reason='incorrect control')
            else:
                result['readback']=describe(q,replay[0]['actual'])
                result['status']='proved' if replay[0]['actual']==replay[0]['expected'] else 'refuted'
        elif run.returncode!=0 and 'Tactic `decide` proved that the proposition' in msg and 'is false' in msg:
            result['status']='disagreement'
        if result['status'] in ('unknown','disagreement'): result.update(regression=record,candidate=candidate)
    except subprocess.TimeoutExpired: result['reason']='timeout'
    except FileNotFoundError: result['reason']='Lean not installed'
    result['ms']=round(1000*(time.perf_counter()-start),3)
    return result
