# glc-prov: method
"""Planted faults and time limits for the ten pinned solver programs under formal/z3 that carry none of their own.

Usage: python3 -B tools/proof_callers.py    (a Python with z3 and cvc5)
The files are pinned by digests, so the checks stand here. Every program first has to answer a small synthetic question rightly,
and then one fault is planted in what it reads or builds, which its own check must refuse. Each runs in its own process with a
limit of LIMIT seconds; an overrun is a failure. That is also the time limit of ptbox.py and ptguard.py, which set none;
single.py gets one through the global Z3 setting, and a question it cannot finish must come back as None. Modules and data that
are not published are replaced by the stand-ins below. Nothing here reads a law text.
"""
import collections, json, subprocess, sys, time, types
from fractions import Fraction
from pathlib import Path

import z3

HERE = Path(__file__).resolve().parents[1] / 'formal/z3'
LIMIT = 120


def use(folder, **stand_ins):
    sys.path.insert(0, str(HERE / folder))
    for name, items in stand_ins.items():
        m = types.ModuleType(name); m.__dict__.update(items); sys.modules[name] = m


def refused(call, *kinds):
    try: call()
    except (kinds or (AssertionError,)): return
    raise SystemExit('the planted fault was not refused')


def need(ok, what):
    if not ok: raise SystemExit(what)


def slate(least=40, frac=10):
    """An invented electorate for the programs on population: five regions, four seats a district."""
    return dict(names=['A', 'B', 'C', 'M', 'Z'], districts=[['a1', 'a2'], ['b1', 'b2'], ['c1', 'c2']],
                values=dict(seats=72, min=least, trigger=20, frac=frac), record='synthetic')


def population():
    use('compose'); import population as m
    d = slate(10); rows = m.make(d); r = m.ask(d, rows, full=False)
    need(r['decided'] and r['steps']['positive']['result'] == 'sat', 'no slate found')
    build = m.build
    def planted(*a):
        bg, law, xs = build(*a); law['limit'] = z3.Not(law['limit']); return bg, law, xs
    m.build = planted          # the solver is told to break the limit on alternates; the replay counts them
    refused(lambda: m.ask(d, rows, full=False))


def certificate():
    """The smallest unsatisfiable slate and its arithmetic certificate."""
    use('compose'); import population as m, popcert
    d = slate(); rows = m.make(d); p = m.ask(d, rows)
    need({'seats', 'regions', 'fields', 'limit'} <= set(p.get('core', [])), 'no unsatisfiable slate')
    rec = dict(rows=rows, projection=p, source=d)
    return m, popcert, d, rec, popcert.proof(rec, d)


def holds(x):
    """Recheck a certificate of popcert.py with integers alone: every step, and 0 > 0 at the end."""
    rows = [dict(r) for r in x['inputs']]
    def add(parts):
        t = collections.Counter()
        for r, k in parts:
            if k < 0: return None
            for i, v in r.items(): t[i] += k * v
        return {i: v for i, v in t.items() if v}
    def cut(claim, d, parts):   # sum of parts gives d*claim up to rounding of the constant
        t = add(parts)
        if t is None or d < 1: return False
        a = {i: v for i, v in claim.items() if v and i != -1}; b = {i: v for i, v in t.items() if i != -1}
        return b == {i: d * v for i, v in a.items()} and claim.get(-1, 0) <= -(-t.get(-1, 0) // d)
    for claim, cuts, last in x['derivations']:
        # suppose the claim fails: for whole numbers its negation is 1 - claim <= 0
        neg = {i: -v for i, v in claim.items()}; neg[-1] = neg.get(-1, 0) + 1
        have = rows + [neg]
        for c, d, parts in cuts:
            if not cut(c, d, [(have[i], k) for i, k in parts]): return False
            have.append(dict(c))
        if last and not (cuts and len(cuts) == 1 and cuts[0][0] == claim):
            t = add([(have[i], k) for i, k in last])
            if t is None or set(t) != {-1} or t[-1] <= 0: return False
        rows.append(dict(claim))
    t = add([(rows[i], k) for i, k in x['final']])
    return t is not None and set(t) == {-1} and t[-1] > 0


def popcert():
    m, c, d, rec, x = certificate()
    need(holds(x), 'the certificate does not add up')
    i, k = x['final'][0]
    need(not holds(dict(x, final=[(i, k + 1)] + x['final'][1:])), 'a changed multiplier was accepted')
    rows = [tuple(r) for r in rec['rows']]; r = rows[0]; rows[0] = (*r[:-1], r[-1] + 1)
    refused(lambda: c.proof(dict(rec, rows=rows), d))     # one person more than in the solver's question


def ptguard():
    m, c, d, rec, x = certificate(); import ptguard as g
    w = json.loads(json.dumps(c.wire(x))); g.match(w, rec)
    w['inputs'][0][1][0][1] += 1
    refused(lambda: g.match(w, rec))


def ptbox():
    m, c, d, rec, x = certificate(); import ptbox as b
    need(b.rows(rec) == json.loads(json.dumps(c.wire(x)))['inputs'], 'the two readers differ')
    bad = json.loads(json.dumps(rec)); k = bad['projection']['core'][0]; a = bad['projection']['assertions']
    a[k] = '(and ' + a[k] + ' (<= principal_0 0))'
    refused(lambda: b.rows(bad))


def clockcheck():
    """A notice clock of `lag` days that moves from a weekend to Tuesday, against `lead` days of notice."""
    shift = {6: 3, 0: 2}
    def engine(weekend):
        class Atom:
            def __init__(self, v): self.value = v
        class Engine:
            def __init__(self, p): self.p = p
            def check(self, _, fs):
                s = z3.SolverFor('QF_LIA'); s.set(timeout=5000); s.add(*[f for _, f in fs])
                return dict(result=str(s.check()), us=0)
            def answer(self, q):
                return dict(verdict='UNKNOWN', positive=self.check((), self.p.bg + q.test), background_indices=[0, 1])
        def extract(a):
            lag, lead = a; w, dd, t = z3.Ints('w d t'); on = (w + lag) % 7
            move = z3.If(on == 6, weekend[6], z3.If(on == 0, weekend[0], 0))
            return types.SimpleNamespace(bg=[('from Monday', w >= 1), ('to Sunday', w <= 7)], lag=lag, lead=lead, e=(dd == lag + move, t >= 0, t + lead <= dd),
                atoms={'lag': Atom(lag), 'lead': Atom(types.SimpleNamespace(constant=-lead))})
        def asks(p):
            q = types.SimpleNamespace(kind='special:presidency:707.1', test=[('clock', (0, 'x', 'lag')), ('on the day or later', p.e[1]), ('notice', (0, 'x', 'lead'))])
            class Test(list):
                def __radd__(self, other): return other + [('clock', p.e[0]), ('later', p.e[1]), ('notice', p.e[2])]
            q.test = Test(q.test); return [None, None, None, q]
        class E(Engine):
            def answer(self, q): return dict(verdict='UNKNOWN', positive=self.check((), [] + self.p.bg + q.test), background_indices=[0, 1])
        def second(p, fs):
            s = z3.SolverFor('QF_LIA'); s.set(timeout=5000); s.add(*fs); return str(s.check())
        return dict(twin=None, raw=None, asks=asks, extract=extract, Engine=E, cvc_check=second, AND=None, NOT=None, OR=None, digest=None, dump=None)
    use('compose', testdates=engine(shift)); import clockcheck as m
    seen = {m.case((lag, lead))['observed'] for lag in range(48, 53) for lead in range(48, 58)}
    need(seen == {'sat', 'unsat'}, 'the clock never changes its answer')
    m.__dict__.update({k: v for k, v in engine({6: 2, 0: 2}).items() if v})      # Saturday to Monday
    def all_of():
        for lead in range(48, 58): m.case((50, lead))
    refused(all_of)


def routing():
    names = dict(z3=z3, json=json, time=time, Counter=collections.Counter, defaultdict=collections.defaultdict, digest=lambda s: s)
    use('compose', offline=names); import routing as m
    x = z3.Int('x'); fs = [(x > 3, 'sat'), (z3.And(x > 3, x < 3), 'unsat')]
    m.source = lambda: [('t', f, v) for f, v in fs]; m.replay()
    m.source = lambda: [('t', fs[1][0], 'sat')]
    refused(m.replay)


def encodings():
    use('encodings'); from formal import schema, solver
    schema.engine = lambda: 'synthetic'; z3.get_version_string = lambda: '4.15.4'     # the pinned digests and version are not the point here
    doc = dict(part='1', unit='article', act_id='invented', prov_id='invented#1', lang='en', cc='xx', file='none', start=0, end=1, sha='0' * 64)
    q = dict(doc=doc, second=None, law='invented', edition='1', unit='year', scope='synthetic', hit='an age in no band or in two', template='bands',
             domain=[0, 100], rules=dict(rows=[[0, 17], [18, 100]]), decided=[dict(x=17, hit=False, basis='by hand'), dict(x=18, hit=False, basis='by hand')],
             twin=dict(rules=dict(rows=[[0, 17], [19, 100]]), x=18))
    r = solver.solve(schema.lock(q)); need(r['status'] == 'clear' and r['twin_caught'], 'bands: ' + str(r['status']))
    build = solver.compile_rules
    def planted(t, rules, x):   # the last age of the first band is left out
        rules = json.loads(json.dumps(rules)); rules['rows'][0][1] -= 1; return build(t, rules, x)
    solver.compile_rules = planted
    r = solver.solve(schema.lock(q)); need(r['status'] == 'disagreement' and not r['usable'], 'the planted fault was not refused')


def ladder(name):
    """A two-band charge, y classes, one step. rate = (a + b*(x-start) + c*y)/1; question: does the charge fall when x grows by one?"""
    def pay(q, x, y):
        i = max(j for j, v in enumerate(q['starts'][:-1]) if x >= v); u = x
        for a, b, c, d, e, f in q['chain'][i]: u = (u * (a + (b * (x - q['starts'][i]) + c * y) // d)) // e + f
        return u
    def plan(q, probe=False):
        for x in range(q['starts'][-1] - 1):
            for y in range(q['classes'] + 1):
                if pay(q, x, y) > pay(q, x + 1, y): return True, [x, y]
        return False, None
    def verify(q, ans, packet): return pay(q, *packet) > pay(q, packet[0] + 1, packet[1]) if ans else not plan(q)[0]
    use('questions/ladder', eval=dict(audit=lambda q: None, plan=plan, verify=verify), source=dict(json=json, ROOT=Path('.')))
    m = __import__(name)
    def q(second): return dict(starts=[0, 10, 21], chain=[[(2, 0, 0, 1, 1, 0)], [(second, 0, 0, 1, 1, 0)]], classes=1, objective='drop')
    for mode in ('flat250', 'share100', 'split100'):
        need(m.one(q(3), mode)['answer'] is False and m.one(q(1), mode)['answer'] is True, mode + ': wrong answer')
    ask = m.symbolic
    m.symbolic = lambda x, *a: ask(q(1), *a)      # the solver is asked about another schedule
    refused(lambda: m.one(q(3), 'split100'))


def single():
    use('questions'); import single as m
    def holes(n):      # n+1 pigeons, n holes
        v = lambda i, j: i * n + j + 1
        return [[v(i, j) for j in range(n)] for i in range(n + 1)] + [[-v(i, j), -v(k, j)] for j in range(n) for i in range(n + 1) for k in range(i)]
    z3.set_param('timeout', 1000)
    need(m.smt('sat', holes(3)) is True and m.smt('sat', holes(3)[1:]) is False, 'wrong answer')
    t = time.monotonic(); r = m.smt('sat', holes(13))
    need(r is None and time.monotonic() - t < 20, f'an unfinished question gave {r!r}')
    x = [[1, 2], [-1], [-2]]; need(m.smt('sat', x) is True and m.script('sat', x) is True, 'wrong answer')
    need(m.smt('sat', x[:2]) != m.script('sat', x), 'a dropped clause went unseen')


CASES = dict(population=population, popcert=popcert, ptguard=ptguard, ptbox=ptbox, clockcheck=clockcheck, routing=routing, solver=encodings,
             search=lambda: ladder('search'), search2=lambda: ladder('search2'), single=single)


def main():
    bad = []
    for name in CASES:
        try: r = subprocess.run([sys.executable, '-B', __file__, name], capture_output=True, text=True, timeout=LIMIT); why = '' if r.returncode == 0 else (r.stderr or r.stdout).strip()[-900:] or 'failed'
        except subprocess.TimeoutExpired: why = f'over {LIMIT} s'
        if why: bad.append(f'{name}: {why}')
    print(f'{len(CASES)} programs, each with one planted fault refused, {len(bad)} failed')
    for b in bad: print('FAIL', b)
    return bool(bad)


if __name__ == '__main__':
    sys.exit(CASES[sys.argv[1]]() if len(sys.argv) > 1 else main())
