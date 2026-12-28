"""Rebuild and rerun every recorded solver question in this folder.

    python proofs/z3/questions/replay.py [--jobs 5] [--seed 1] [--only kit-limits] [--second]

Each .jsonl row carries its complete input in `input`, so nothing outside this folder is needed.
Every row says in `role` what it can show, and the totals are printed by role:
  question about a text  figures read from a law, put to the solver
  record comparison      two dates or numbers of one document in two registers, or a date against an end of validity
  supposed circle        a cross-reference, with the supposition that nothing else decides the case: only seven different
                         formulas in all these rows; proved once for circles of any length by `settled_iff` in
                         proofs/lean/lib/QuestionRows.lean. No row shows that a law is circular.
  trivial control        a figure compared with itself: true by construction, no proof about law. Two provisions that
                         state the same figure give such a row; what was learned is in the reading, not in the answer.
  planted change         a figure was changed on purpose and the change must be found; `changed` gives the figure asked and the one printed
  test of a check        no law: a pair, a list, a size. The general theorems are in QuestionRows.lean, with the single
                         and detect rows as instances in proofs/lean/pipeline/general-lemma-or-test/QuestionInstances.lean
  withdrawn              the reading was wrong; the reason is in `withdrawn`
Rows without `source`: tests and illustrations have none. Where the key of a row is a digest, the provision was looked for by its
figures: each has to stand at its recorded character, and one held provision only may fit. On rows whose text was known this named
no wrong one. Nine Swiss headings name the German text only: French, Italian and Romansh print the figure at the same place.
21 Rwandan headings fit English and French; English is named, as nine other rows fit English only. "Choose one potential paragraph": `source` is the article of the constitution that is cited; the citing text was
not recorded. What is still without a source is closed, its origin is lost:
  parallel citation identity, item or role requirement of a destination table   no country text, article or place was recorded
  convention cited in two countries   only the month and the day: many provisions of each country cite the convention
  the other cross-references, joint end points and days of a directive   several held provisions fit, or none does today

A row passes only if every step gives its expected answer; `unknown` and time-outs fail. Exit 1 on any failure.
Each row is then replayed with the opposite answer written in, and that must fail.
`--second` puts every query to cvc5 as well (pip install cvc5) and requires the same answer.

What is checked for each kind of row
  kit-*     The rule is encoded for Z3 and, separately, evaluated by plain integer arithmetic.
            (a) the recorded answer on the recorded range of cases;
            (b) the exact set of cases that satisfy the question over ALL integers (`exact` in the row), proved
                equal to the Z3 encoding with no bound on the case;
            (c) the planted change (`input.twin`) must be told apart: the exact set proved for the rule must be
                refuted for the changed rule.
            LEMMA below proves, for all end points, that a rule made of ranges can only change its answer at the
            start of a range or just after its end. That is why (b) needs only finitely many cases.
            `source` names the file of the country law repository, its sha256 and the bytes that were read;
            `register` a date taken from the official register of European Union acts instead.
  single-*  The recorded formula, the same question rebuilt from its source rows, and a direct computation.
  detect-*  The recorded pair of numbers under the recorded test.
  bench-*, many-*  Size experiments. The question is rerun for the recorded size and source, with a
            certificate (order, cycle, path or closed set) that is checked on its own. Rows that once ran out of
            time carry the answer found since in `resolved`.
"""
import argparse, collections, datetime, itertools, json, re, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import z3

HERE = Path(__file__).resolve().parent
GRAPHS = HERE / 'graphs.json'
SEED = 0
SECOND = False
LIMIT = 20000


class Bad(Exception): pass


def need(ok, what):
    if not ok: raise Bad(what)


def cvc5_says(text):
    import cvc5
    tm = cvc5.TermManager(); s = cvc5.Solver(tm); s.setOption('tlimit-per', str(LIMIT)); p = cvc5.InputParser(s)
    p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, '(set-logic ALL)\n' + text + '\n(check-sat)', 'q'); out = ''
    while not (c := p.nextCommand()).isNull(): out += c.invoke(s, p.getSymbolManager())
    return out.strip()


def ask(*fs, want=None, what=''):
    s = z3.Solver(); s.set(timeout=LIMIT, random_seed=SEED); s.add(*fs)
    text = s.sexpr() if SECOND else ''
    r = str(s.check())
    need(r in ('sat', 'unsat'), f'{what}: {r}')
    if text and 'at-least' not in text: need(cvc5_says(text) == r, f'{what}: the second solver disagrees')
    if want: need(r == want, f'{what}: {r}, expected {want}')
    return r, (s.model() if r == 'sat' else None)


# ---------- rules made of ranges ----------

def any_of(*c):
    c = c[0] if len(c) == 1 and isinstance(c[0], list) else c
    return z3.Or(*c) if c else z3.BoolVal(False)


def all_of(*c):
    c = c[0] if len(c) == 1 and isinstance(c[0], list) else c
    return z3.And(*c) if c else z3.BoolVal(True)


def encode(t, r, x):
    """The question as a Z3 formula in the case number x."""
    A, O, N = all_of, any_of, z3.Not
    has = lambda c: A(c[0] <= x, x <= c[1])
    union = lambda cs: O([has(c) for c in cs])
    if t == 'bands': return z3.Sum([z3.If(has(c), 1, 0) for c in r['rows']]) != 1
    if t == 'impossible': return A([has(c) for c in r['rows']])
    if t in ('limits', 'countries', 'clocks'):
        if t == 'clocks':
            def side(c):
                if c['period'] == 'hour': return A(x >= c['start'], x - c['start'] - c['excluded_hours'] <= c['amount'])
                day = (x - c['excluded_hours']) / 24 - z3.IntVal(c['start']) / 24
                return A(x >= c['start'], day + (1 if c['include_first'] else 0) <= c['amount'])
        else: side = union
        a, b = side(r['a']), side(r['b'])
        return {'either': a != b, 'same': a == b, 'a_only': A(a, N(b)), 'b_only': A(b, N(a)),
                'both': A(a, b), 'neither': N(O(a, b))}[r.get('mode', 'either')]
    if t == 'power':
        return O([A(has(a['when']), N(union([g['when'] for g in r['grants'] if g['actor'] == a['actor']])))
                  for a in r['acts']])
    if t == 'outcomes':
        rows = r['rows']; g = [has(w['when']) for w in rows]
        above = lambda p, q: next((b > a for a, b in zip(p, q) if a != b), False)
        win = [A(g[i], *[N(g[j]) for j in range(len(rows)) if above(rows[i]['rank'], rows[j]['rank'])])
               for i in range(len(rows))]
        return O([A(win[i], win[j]) for i in range(len(rows)) for j in range(i) if rows[i]['answer'] != rows[j]['answer']])
    if t == 'circle':
        def go(v):
            for s in r['steps']: v = O(union(s['yes']), A(N(union(s['no'])), v if s['otherwise'] == 'copy' else N(v)))
            return v
        f, g = go(z3.BoolVal(False)), go(z3.BoolVal(True))
        return N(A(z3.Or(N(f), g), z3.Or(f, N(g))))          # both values, or neither, reproduce themselves
    if t == 'chain':
        names = ['live', 'dead', 'unknown', *r['nodes']]
        n = z3.IntVal(-1)
        for e in r['entries']: n = z3.If(has(e['when']), names.index(e['to']), n)
        for _ in r['nodes']:
            step = n
            for i, k in list(enumerate(names))[3:]: step = z3.If(n == i, names.index(r['nodes'][k]), step)
            n = step
        return O(n == 1, n >= 3)
    raise Bad('template ' + t)


def value(t, r, x):
    """The same question by direct computation, sharing no code with encode()."""
    inside = lambda c: c[0] <= x <= c[1]
    if t == 'bands': return sum(map(inside, r['rows'])) != 1
    if t == 'impossible': return all(map(inside, r['rows']))
    if t in ('limits', 'countries', 'clocks'):
        if t == 'clocks':
            def side(c):
                if x < c['start']: return False
                if c['period'] == 'hour': return x <= c['start'] + c['amount'] + c['excluded_hours']
                last = c['start'] // 24 + c['amount'] - bool(c['include_first'])
                return x <= 24 * last + 23 + c['excluded_hours']
        else: side = lambda cs: any(map(inside, cs))
        a, b = side(r['a']), side(r['b'])
        return dict(either=a != b, same=a == b, a_only=a and not b, b_only=b and not a, both=a and b,
                    neither=not a and not b)[r.get('mode', 'either')]
    if t == 'power':
        return any(inside(a['when']) and not any(g['actor'] == a['actor'] and inside(g['when']) for g in r['grants'])
                   for a in r['acts'])
    if t == 'outcomes':
        live = [w for w in r['rows'] if inside(w['when'])]
        top = [w for w in live if not any(list(v['rank']) > list(w['rank']) for v in live)]
        return len({json.dumps(w['answer']) for w in top}) > 1
    if t == 'circle':
        def go(v):
            for s in r['steps']:
                if any(map(inside, s['yes'])): v = True
                elif any(map(inside, s['no'])): v = False
                elif s['otherwise'] != 'copy': v = not v
            return v
        return sum(go(v) == v for v in (False, True)) != 1
    if t == 'chain':
        at = None
        for e in r['entries']:
            if inside(e['when']): at = e['to']
        seen = set()
        while at in r['nodes'] and at not in seen: seen.add(at); at = r['nodes'][at]
        return at == 'dead' or at in seen
    raise Bad('template ' + t)


def turns(t, r):
    """Every case at which the answer can change: range starts, and one past each range end."""
    if t == 'clocks':
        out = set()
        for c in (r['a'], r['b']):
            out.add(c['start'])
            out.add((c['start'] + c['amount'] if c['period'] == 'hour'
                     else 24 * (c['start'] // 24 + c['amount'] - bool(c['include_first'])) + 23) + c['excluded_hours'] + 1)
        return sorted(out)
    out = set()
    def walk(v):
        if isinstance(v, dict):
            for k, w in v.items():
                if k not in ('rank', 'order'): walk(w)
        elif isinstance(v, list):
            if len(v) == 2 and all(type(i) is int for i in v): out.update((v[0], v[1] + 1))
            else:
                for w in v: walk(w)
    walk(r); return sorted(out)


def exact(t, r):
    """The answer over all integers, as disjoint ranges; None stands for no limit on that side."""
    p = turns(t, r); cuts = [None, *p]; out = []
    for i, a in enumerate(cuts):
        b = p[i] - 1 if i < len(p) else None
        if value(t, r, a if a is not None else (p[0] - 1 if p else 0)):
            if out and out[-1][1] is not None and a is not None and out[-1][1] + 1 == a: out[-1][1] = b
            else: out.append([a, b])
    return out


def member(ranges, x):
    return any_of([all_of(*([x >= a] if a is not None else []), *([x <= b] if b is not None else [])) for a, b in ranges])


def LEMMA():
    """For all a, b, x, y: if no turning point of [a, b] lies in (y, x], the range answers alike at y and x.
    Any combination of ranges by and, or, not, counting or copying then answers alike too."""
    a, b, x, y = z3.Ints('a b x y')
    same = z3.And(a <= x, x <= b) == z3.And(a <= y, y <= b)
    calm = z3.And(z3.Not(z3.And(y < a, a <= x)), z3.Not(z3.And(y < b + 1, b + 1 <= x)))
    ask(y <= x, calm, z3.Not(same), want='unsat', what='range lemma')
    ask(y <= x, calm, want='sat', what='range lemma premises')
    ask(y <= x, z3.Not(z3.And(y < a, a <= x)), z3.Not(same), want='sat', what='range lemma without the end point')
    # The day clock: counting whole days, then adding the excluded hours, is the closed end used in turns().
    s, n, e, i = z3.Ints('s n e i')
    ask((x - e) / 24 - s / 24 + i <= n, z3.Not(x <= 24 * (s / 24 + n - i) + 23 + e), want='unsat', what='day clock')
    ask(x <= 24 * (s / 24 + n - i) + 23 + e, z3.Not((x - e) / 24 - s / 24 + i <= n), want='unsat', what='day clock, back')
    ask(x <= 24 * (s / 24 + n - i) + 24 + e, z3.Not((x - e) / 24 - s / 24 + i <= n), want='sat', what='day clock, one hour more')
    # Two non-empty ranges accept the same cases exactly when both ends agree; one of the ends or the case just past
    # one shows any difference. So a comparison of two figures is clear only if the figures are the same.
    c, d = z3.Ints('c d'); in1 = lambda v: z3.And(a <= v, v <= b); in2 = lambda v: z3.And(c <= v, v <= d)
    ask(a <= b, c <= d, z3.Or(a != c, b != d), *[in1(v) == in2(v) for v in (a, b, c, d)], want='unsat', what='two ranges')
    ask(a <= b, c <= d, a == c, b == d, in1(x) != in2(x), want='unsat', what='two ranges, back')
    ask(a <= b, c <= d, z3.Or(a != c, b != d), in1(a) == in2(a), in1(c) == in2(c), want='sat', what='two ranges, lower ends only')


RECORD = re.compile(r'Supplied negative flag|Assume request on|one instrument; A local day|one calendar day in \d{4}-\d\d; citation|Parallel citation identity')

def role(row):
    """What the row can show. Only the last kind asks something about the text of a law; the row states it in `role`."""
    q = row['input']; words = row['law'] + ' | ' + row['question']
    if 'withdrawn' in row: return 'withdrawn'
    if not row['family_code'].startswith('kit:'): return 'test of a check'
    t, r = q['template'], q['rules']
    if t in ('limits', 'countries', 'clocks') and r['a'] == r['b'] and r.get('mode', 'either') == 'either': return 'trivial control'     # a figure against itself
    if t in ('outcomes', 'impossible') and re.search(r'both caps \d+$', words): return 'trivial control'                     # the same, in other words
    m = re.match(r'Literal joint endpoints .*? x at least (\d+) and at most (\d+)', row['question'])
    if 'changed' in row or 'plant:' in row['question'] or m and int(m[1]) > int(m[2]): return 'planted change'      # a minimum above the maximum was written in on purpose
    if t == 'circle': return 'supposed circle'                 # the law gives a cross-reference; that nothing else decides the case is supposed
    if RECORD.search(words): return 'record comparison'
    if row['countries'] == ['zz'] or 'grammar trial' in words: return 'test of a check'
    return 'question about a text'


CACHE = {}

def kit(row):
    q = row['input']; t, r, (lo, hi) = q['template'], q['rules'], q['domain']
    rec = json.loads(row['result']); key = json.dumps([t, r, lo, hi, q['twin']['rules']], sort_keys=True)
    if key not in CACHE:
        x = z3.Int('case'); p = encode(t, r, x); ranges = exact(t, r)
        ask(x >= lo, x <= hi, want='sat', what='range of cases')
        got, m = ask(x >= lo, x <= hi, p, what='question')
        ask(p != member(ranges, x), want='unsat', what='exact answer over all integers')
        other = encode(t, q['twin']['rules'], x)
        ask(other != member(ranges, x), want='sat', what='planted change not noticed')
        need(value(t, r, q['twin']['x']) != value(t, q['twin']['rules'], q['twin']['x']), 'planted change at its case')
        CACHE[key] = got, ranges
    got, ranges = CACHE[key]
    need(got == rec['both'], f"recorded {rec['both']}, now {got}")
    need(rec['status'] == ('hit' if (got == 'sat') != (t == 'impossible') else 'clear'), 'status')
    if rec['example'] is not None:
        need(lo <= rec['example'] <= hi and value(t, r, rec['example']), 'recorded example')
    need(bool(row.get('same_reading')) == (t in ('limits', 'countries', 'clocks') and r['a'] == r['b']), 'same_reading')
    need(row.get('exact') == ranges, f"exact set is {ranges}")


# ---------- single questions ----------

def sym(w): return int.from_bytes(b'\1' + w.encode(), 'big')
def ints(a): return [int(i) for i in a]
def pairs(a): return list(zip(a[::2], a[1::2]))
def leap(y): return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def compute(op, w):
    """Direct answer from the source rows."""
    a = w[0]; b = w[1] if len(w) > 1 else None
    if op == 'dup': return len(set(a)) < len(a)
    if op == 'repeat': return any(i == j for i, j in itertools.pairwise(a))
    if op == 'skip': return any(j > i + 1 for i, j in itertools.pairwise(ints(a)))
    if op == 'omit': return len(b) == len(a) + 1 and any(b[:i] + b[i + 1:] == a for i in range(len(b)))
    if op == 'balance':
        d = 0
        for c in a[0]:
            d += 1 if c == '(' else -1
            if d < 0: return True
        return d != 0
    if op == 'absent': return bool(set(a) - set(b))
    if op == 'subset': return bool(set(b) - set(a))
    if op == 'sets': return set(a) != set(b)
    if op in ('ne', 'clash'): return a[0] != b[0]
    if op == 'short': return int(a[0]) == 0
    if op == 'length': return len(a[0]) != 4
    if op == 'date':
        y, m, d = ints(a[0].split('-'))
        return not (1 <= y <= 9999 and 1 <= m <= 12 and 1 <= d <= [31, 28 + leap(y), 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])
    if op == 'weekday': return datetime.date.fromisoformat(a[0]).weekday() != int(b[0])
    if op in ('gt', 'capacity', 'limit'): return int(a[0]) > int(b[0])
    if op == 'floor': return int(a[0]) < int(b[0])
    if op == 'both': return int(a[0]) == int(b[0]) == 1
    if op == 'neither': return int(a[0]) == int(b[0]) == 0
    if op == 'outside': return not int(b[0]) <= int(a[0]) <= int(b[1])
    if op == 'sum': return sum(ints(b)) != int(a[0])
    if op == 'product':
        p, i, j, k, t = ints(a); return p * i ** k != t * j ** k
    if op in ('gap', 'overlap', 'empty'):
        if op == 'gap':
            lo, hi = ints(a); at = lo
            for l, h in sorted(pairs(ints(b))):
                if l > at: break
                at = max(at, h + 1)
            return at <= hi
        c = sorted(pairs(ints(a)))
        if op == 'empty': return max(l for l, _ in c) > min(h for _, h in c)
        return any(q[0] <= p[1] for p, q in itertools.combinations(c, 2))
    if op == 'defeat':
        c = pairs(ints(a)); top = max(i for i, _ in c); return {j for i, j in c if i == top} == {-1, 1}
    if op in ('cycle', 'diff'):
        e = [(i, j, -1) for i, j in pairs(a)] if op == 'cycle' else [(a[i], a[i + 1], int(a[i + 2])) for i in range(0, len(a), 3)]
        vs = {v for i, j, _ in e for v in (i, j)}; d = dict.fromkeys(vs, 0)
        for _ in vs:
            for i, j, c in e: d[i] = min(d[i], d[j] + c)
        return any(d[i] > d[j] + c for i, j, c in e)
    if op == 'reach':
        seen = {a[0]}
        while True:
            new = {j for i, j in pairs(b) if i in seen} - seen
            if not new: return a[1] not in seen
            seen |= new
    if op == 'sat':
        n = max(abs(int(i)) for c in w for i in c)
        return not any(all(any((int(i) > 0) == v[abs(int(i)) - 1] for i in c) for c in w)
                       for v in itertools.product((False, True), repeat=n))
    if op == 'fixed':
        f = lambda v: tuple(j == 'T' if j in 'TF' else v[abs(int(j)) - 1] == (int(j) > 0) for j in a)
        return sum(f(v) == v for v in itertools.product((False, True), repeat=len(a))) != 1
    raise Bad('operation ' + op)


NAME = re.compile(r'\|([^|]+)\||(?<![\w:!])([A-Za-z_]\w*(?:__\d+)?)')
def parse(smt):
    """The recorded formula. Names are declared by how they are used: numbers unless only true or false fits."""
    names = {a or b for a, b in NAME.findall(smt)} - {'and', 'or', 'not', 'let', 'distinct', 'ite', 'mod', 'div', 'true', 'false', 'at', 'least', '_'}
    names = {n for n in names if not n.startswith('a!')}
    for sort in (('Bool', 'Int') if re.search(r'true|false|=>', smt) else ('Int', 'Bool')):
        try: return z3.parse_smt2_string(''.join(f'(declare-const |{n}| {sort})' for n in names) + f'(assert {smt})')
        except z3.Z3Exception as e: err = e
    raise Bad(f'formula does not parse: {err}')


POSITIVE_IF_UNSAT = {'empty', 'cycle', 'diff', 'sat'}

def single(row):
    q = row['input']; rec = json.loads(row['result']); op = q['op']
    now = [ask(*parse(f), what='formula')[0] for f in q['formulas']]
    need(now == [s for s, _ in rec['subchecks']], f'recorded {rec["subchecks"]}, now {now}')
    for f, (s, w) in zip(q['formulas'], rec['subchecks']):
        if s == 'sat' and w:                        # the recorded example really satisfies the formula
            fs = parse(f); vs = {str(v): v for g in fs for v in z3.z3util.get_vars(g)}
            ask(*fs, *[vs[k] == (z3.BoolVal(v == 'True') if z3.is_bool(vs[k]) else int(v)) for k, v in w.items() if k in vs],
                want='sat', what='recorded example')
    truth = compute(op, q['rows'])
    need(truth == rec['answer'], f'direct computation gives {truth}')
    if op == 'fixed': seen = now[0] == 'unsat' or now[1] == 'sat'
    else: seen = (now[0] == 'unsat') == (op in POSITIVE_IF_UNSAT)
    if op == 'reach': seen = now[0] == 'sat'
    need(seen == rec['answer'], 'formula and answer disagree')
    # Every constant of the formula comes from the source rows (or is a fixed calendar constant).
    if op in ('ne', 'clash', 'dup', 'repeat', 'absent', 'subset', 'sets'):
        have = set(map(int, re.findall(r'(?<![\w!])\d{4,}', q['formulas'][0])))
        need(have <= {sym(w) for r in q['rows'] for w in r}, 'constant not from the rows')


# ---------- pairs, sizes, graphs ----------

def detect(row):
    q = row['input']; a, b = z3.Ints('a b')
    f = {'same': a == b, 'unique': a != b, 'bounded': z3.And(a >= 1, a <= b), 'future': a >= b}[q['op']]
    want = json.loads(row['result']); fixed = [a == q['x'], b == q['y']]
    ask(*fixed, f, want=want, what='pair'); ask(*fixed, z3.Not(f), want='unsat' if want == 'sat' else 'sat', what='opposite')


def data(source): return next(g for g in json.loads(GRAPHS.read_text()) if g['cc'] == source)


def ranked(n, edges):
    """An order placing every edge forwards, or the edges of one cycle."""
    out = collections.defaultdict(list); deg = [0] * n
    for i, j in edges: out[i].append(j); deg[j] += 1
    q = [i for i in range(n) if not deg[i]]; rank = {}
    while q:
        i = q.pop(); rank[i] = len(rank)
        for j in out[i]:
            deg[j] -= 1
            if not deg[j]: q.append(j)
    if len(rank) == n: return rank, None
    back = {j: i for i, j in edges if i not in rank and j not in rank}
    at = next(iter(back)); seen = {}
    while at not in seen: seen[at] = len(seen); at = back[at]
    loop = [v for v, k in seen.items() if k >= seen[at]]
    return None, [(back[v], v) for v in loop]


def answer_cycle(n, edges):
    rank, loop = ranked(n, edges)
    v = lambda i: z3.Int(f'v{i}')
    if loop:
        need(set(loop) <= set(edges), 'cycle edges'); ask(*[v(i) - v(j) <= -1 for i, j in loop], want='unsat', what='cycle'); return True
    need(all(rank[i] < rank[j] for i, j in edges), 'order')          # a model of every constraint, checked edge by edge
    if n <= 2000: ask(*[v(i) - v(j) <= -1 for i, j in edges], want='sat', what='order')
    return False


def bench(row):
    q = row['input']; n = q['n']; task = q['task']
    if q['source'] != 'gen': g = data(q['source'])
    if task == 'duplicate':
        a = g['numbers'][:n] if q['source'] != 'gen' else list(range(n))
        got = ask(z3.Distinct([z3.IntVal(i) for i in a]) if n > 1 else z3.BoolVal(True), what='distinct')[0] == 'unsat'
        need(got == (len(set(a)) < len(a)), 'direct count')
    elif task == 'cycle':
        e = [(i, i + 1) for i in range(n - 1)] if q['source'] == 'gen' else [(u, v) for u, v in g['edges'] if u < n and v < n]
        got = answer_cycle(n, e)
    elif task == 'gap':        # bands 100i .. 100i+99 for i < n: no value below 100n is missed, for every n
        x, m = z3.Ints('x m'); band = z3.And(x / 100 >= 0, x / 100 < m, 100 * (x / 100) <= x, x < 100 * (x / 100) + 100)
        ask(x >= 0, x < 100 * m, z3.Not(band), want='unsat', what='bands for every number of bands')
        ask(x >= 0, x <= 100 * m, z3.Not(band), want='sat', what='one value more')
        got = ask(x >= 0, x < 100 * n, z3.Not(z3.substitute(band, (m, z3.IntVal(n)))), what='bands')[0] == 'sat'
    else:                      # k+1 items into k places, one each: counted by places and by items
        k, total = z3.Ints('k total')
        ask(k >= 0, total >= k + 1, total <= k, want='unsat', what='k+1 items, k places, for every k')
        ask(k >= 0, total >= k, total <= k, want='sat', what='k items, k places')
        size = n if task == 'inject' else 6; p = [[z3.Bool(f'p{i}_{j}') for j in range(size)] for i in range(size + 1)]
        if size <= 7:          # the full table of choices as well, where it is small
            ask(*[z3.Or(r) for r in p], *[z3.Not(z3.And(p[i][j], p[h][j])) for i in range(size + 1) for h in range(i) for j in range(size)], want='unsat', what='table')
        got = False            # one impossible group makes any number of independent groups impossible
    rec = row['result'].strip('"'); final = row.get('resolved', rec)
    need(final == str(got).lower(), f'recorded {final}, now {got}')
    need(rec in ('timeout', final), 'recorded answer')


def unique(v): return list(dict.fromkeys(v))
def many(row):
    q = row['input']; n = q['n']; name = q['name']
    if name == 'chain': e = [(i, i + 1) for i in range(n - 1)]
    elif name == 'fork': e = [(i // 2, i) for i in range(1, n)]
    else:
        e = unique((x, y) for x, y in map(tuple, data(name)['edges']) if x != y)
        ix = {v: i for i, v in enumerate(unique(itertools.chain.from_iterable(e)))}
        need(n == len(ix), 'number of nodes'); e = [(ix[x], ix[y]) for x, y in e]
    asks = [(0, n - 1)] if name in ('chain', 'fork') else [e[0]]
    if q['mode'] == 'several': asks = unique([(0, n - 1), (n - 1, 0)] + e[:15] + [(b, a) for a, b in e[:15]])
    out = collections.defaultdict(list)
    for a, b in e: out[a].append(b)
    got = []; h = lambda i: z3.Bool(f'h{i}')
    for a, b in asks:
        back = {a: None}; todo = [a]
        for v in todo:
            for w in out[v]:
                if w not in back: back[w] = v; todo.append(w)
        if b in back:
            path = []; v = b
            while back[v] is not None: path.append((back[v], v)); v = back[v]
            need(set(path) <= set(e), 'path'); ask(h(a), z3.Not(h(b)), *[z3.Implies(h(i), h(j)) for i, j in path], want='unsat', what='path')
        else: need(a in back and b not in back and all(j in back for i, j in e if i in back), 'closed set')
        got.append(b in back)
    rec = json.loads(row['result']); final = row.get('resolved', rec)
    need(final == got, f'recorded {final}, now {got}')
    need(all(r in (None, g) for r, g in zip(rec, got)), 'recorded answer')


KINDS = dict(kit=kit, single=single, detect=detect, bench=bench, many=many)

def opposite(row):
    """The same row with the other answer written in: a replay that lets it pass proves nothing."""
    row = dict(row); kind = row['family_code'].split(':')[0]; rec = json.loads(row['result'])
    if kind == 'kit': rec['both'] = {'sat': 'unsat', 'unsat': 'sat'}[rec['both']]
    elif kind == 'single': rec['answer'] = not rec['answer']
    elif kind == 'detect': rec = {'sat': 'unsat', 'unsat': 'sat'}[rec]
    else:
        key = 'resolved' if 'resolved' in row else 'result'; v = row['resolved'] if key == 'resolved' else rec
        v = [not v[0], *v[1:]] if kind == 'many' else {'true': 'false', 'false': 'true'}[v]
        if key == 'resolved': row['resolved'] = v
        else: rec = v
    row['result'] = json.dumps(rec); return row


def run(job):
    global SEED, SECOND
    path, lines, SEED, SECOND = job; out = []
    for no, line in lines:
        row = json.loads(line)
        check = KINDS[row['family_code'].split(':')[0]]
        try:
            need(row.get('role') == role(row), f'role is {role(row)}'); check(row)
            try: check(opposite(row))
            except Bad: pass
            else: raise Bad('the opposite answer would pass as well')
        except (Bad, KeyError, ValueError, TypeError, z3.Z3Exception) as e: out.append((path, no, row['proof_id'], f'{type(e).__name__}: {e}'))
    return path, len(lines), out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--seed', type=int, default=0); ap.add_argument('--only', default=''); ap.add_argument('--second', action='store_true')
    a = ap.parse_args(); global SEED, SECOND; SEED, SECOND = a.seed, a.second; LEMMA(); jobs = []; t = time.time(); per = collections.Counter(); formulas = set()
    for p in sorted(HERE.glob('*/*.jsonl')):
        if a.only not in str(p): continue
        rows = list(enumerate(p.read_text().splitlines(), 1)); name = str(p.relative_to(HERE)); per.update(json.loads(l)['role'] for _, l in rows)
        if 'circle' in name: formulas |= {json.dumps(json.loads(l)['input']['rules'], sort_keys=True) for _, l in rows}
        answers = {json.loads(l)['result'] if 'detect' in name else str(json.loads(json.loads(l)['result']).get('answer')) for _, l in rows} if re.search('detect|single', name) else set()
        if len(answers) == 1: print(f'note: {name} holds one answer only')
        for i in range(0, len(rows), 250): jobs.append((name, rows[i:i + 250], a.seed, a.second))
    n = 0; bad = []
    with ProcessPoolExecutor(a.jobs) as ex:
        for path, k, b in ex.map(run, jobs): n += k; bad += b
    for b in bad[:40]: print('FAIL', *b)
    for k, v in per.most_common(): print(f'  {v:5} {k}' + (f' ({len(formulas)} different formulas, planted changes included)' if k == 'supposed circle' else ''))
    print(f'{n} questions rerun, {n - len(bad)} as expected, {len(bad)} not; Z3 {z3.get_version_string()}, seed {a.seed}{', and cvc5' if a.second else ''}, {time.time() - t:.0f} s')
    return 1 if bad or not n else 0


if __name__ == '__main__': sys.exit(main())
