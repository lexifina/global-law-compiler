# proof-id: pf-89b2a29ab81e
"""Reusable Z3 encodings for the law lint (see streams/lib/README.md). Add general functions here."""


# ---------------------------------------------------------------------------
# Readings: strictest vs loosest (RDZ3-A, 19 Dec 2026). Memoised; names *_memo to avoid clashing with RDZ3-B compare_readings below.
# ---------------------------------------------------------------------------
import hashlib as _hl, json as _json, os as _os, time as _time, fcntl as _fcntl

def _memo_path():
    p = _os.environ.get('WLL_MEMO')
    if p: return p
    pass  # a local setup line (host or path) is not published
    return d if _os.path.exists(_os.path.dirname(d)) else 'memo_solver.jsonl'

def formula_key_memo(assertions, tag=''):
    """sha256 of the normalised formula (sexpr of the simplified conjunction) + z3 version + tag."""
    import z3 as _z
    f = _z.simplify(_z.And(*assertions)) if assertions else _z.BoolVal(True)
    return _hl.sha256((tag + '|' + _z.get_version_string() + '|' + f.sexpr()).encode()).hexdigest()

def memo_get(key, path=None):
    path = path or _memo_path()
    if not _os.path.exists(path): return None
    hit = None
    with open(path) as fp:
        for line in fp:
            if key in line:
                try:
                    r = _json.loads(line)
                    if r.get('key') == key: hit = r
                except ValueError: pass
    return hit

def memo_put(key, result, witness, seconds, job, path=None):
    path = path or _memo_path()
    row = dict(key=key, result=result, witness=witness, seconds=round(seconds, 3), job=job,
               t=_time.strftime('%Y-%m-%dT%H:%M:%SZ', _time.gmtime()))
    with open(path, 'a') as fp:
        _fcntl.flock(fp, _fcntl.LOCK_EX); fp.write(_json.dumps(row, ensure_ascii=False) + '\n'); _fcntl.flock(fp, _fcntl.LOCK_UN)
    return row

def check_sat(assertions, show=(), seed=0, minimize=(), job='', tag='', use_memo=True):
    """Memoised SAT check of a list of Z3 assertions. Returns (result 'sat'|'unsat'|'unknown', witness dict).
    show: terms whose values form the witness. minimize: terms minimised lexicographically (Optimize)
    so the witness is the smallest concrete case. The memo key ignores the seed (results are seed-independent);
    pass use_memo=False for replay runs that must re-solve."""
    import z3 as _z
    key = formula_key_memo(list(assertions) + [t == t for t in minimize], tag + '|min=' + ','.join(map(str, minimize)))
    if use_memo:
        hit = memo_get(key)
        if hit: return hit['result'], hit['witness']
    t0 = _time.time()
    s = _z.Optimize() if minimize else _z.Solver()
    s.set(random_seed=seed) if not minimize else s.set(priority='lex')
    s.add(*assertions)
    for m in minimize: s.minimize(m)
    r = s.check(); res = str(r); wit = None
    if r == _z.sat:
        M = s.model(); wit = {str(t): str(M.eval(t, model_completion=True)) for t in show}
    memo_put(key, res, wit, _time.time() - t0, job)
    return res, wit

def compare_readings_memo(strict, loose, domain=(), show=(), minimize=(), seed=0, job='', tag='', use_memo=True):
    """Prove two readings of one rule equivalent over the whole typed domain, or give witnesses.
    strict, loose: Z3 Bool formulas over the same variables (e.g. 'eligible under reading S / L').
    domain: list of Z3 constraints that every real case satisfies (types, ranges, definitions).
    Returns dict(equivalent=bool, strict_only=(res, witness), loose_only=(res, witness), empty_strict, empty_loose):
      equivalent  <=> both differences UNSAT (a proof over the whole domain, not a test);
      strict_only = a case the strict reading admits and the loose one refuses (normally unsat);
      loose_only  = a case the loose reading admits and the strict one refuses: the concrete question.
      empty_*     = whether a reading admits nobody at all (UNSAT of domain & reading)."""
    import z3 as _z
    D = list(domain)
    so = check_sat(D + [strict, _z.Not(loose)], show, seed, minimize, job, tag + '|strict_only', use_memo)
    lo = check_sat(D + [loose, _z.Not(strict)], show, seed, minimize, job, tag + '|loose_only', use_memo)
    es = check_sat(D + [strict], show, seed, (), job, tag + '|strict_nonempty', use_memo)
    el = check_sat(D + [loose], show, seed, (), job, tag + '|loose_nonempty', use_memo)
    return dict(equivalent=(so[0] == 'unsat' and lo[0] == 'unsat'), strict_only=so, loose_only=lo,
                empty_strict=(es[0] == 'unsat'), empty_loose=(el[0] == 'unsat'),
                strict_example=es[1], loose_example=el[1])


# ---- readings comparison (RDZ3-B, 19 Dec 2026): quantities, amounts, caps, bands ----
import hashlib as _hl, json as _json
import z3 as _z


def formula_key(assertions, extra=''):
    """Memo key: sha256 of the normalised SMT-LIB text of the assertions + z3 version (+ extra)."""
    s = _z.Solver()
    for a in assertions:
        s.add(a)
    txt = s.sexpr() + '\n;' + _z.get_version_string() + '\n;' + extra
    return _hl.sha256(txt.encode()).hexdigest()


def _model(m, vs):
    out = {}
    for v in vs:
        x = m.eval(v, model_completion=True)
        out[str(v)] = x.as_decimal(6) if _z.is_real(x) and not x.is_int() else str(x)
    return out


def compare_readings(vs, domain, strict, loose, minimize=None, seed=0):
    """Two faithful readings of one rule as z3 predicates over vs, on a domain predicate.
    Proves equivalence over the whole domain (both difference sets unsat) or returns the
    minimal witness of each non-empty difference (minimising the term `minimize`, if given).
    Returns {'equivalent': bool, 'strict_not_loose': witness|None, 'loose_not_strict': witness|None, 'key': memo key}."""
    res = {'key': formula_key([domain, strict, loose], 'compare_readings' + str(minimize))}
    for name, f in (('strict_not_loose', _z.And(domain, strict, _z.Not(loose))),
                    ('loose_not_strict', _z.And(domain, loose, _z.Not(strict)))):
        f = _z.Then("qe", "simplify")(f).as_expr()   # eliminate any quantifier so Optimize can minimise exactly
        o = _z.Optimize()
        _z.set_param("smt.random_seed", seed)
        o.add(f)
        if minimize is not None:
            o.minimize(minimize)
        r = o.check()
        res[name] = _model(o.model(), vs) if r == _z.sat else None
        res[name + '_result'] = str(r)
    res['equivalent'] = res['strict_not_loose'] is None and res['loose_not_strict'] is None
    return res


def satisfiable_with_core(tracked, seed=0):
    """tracked: list of (label, z3 bool). Returns ('sat', model-dict) or ('unsat', sorted core labels)."""
    s = _z.Solver()
    s.set(random_seed=seed)
    for lab, f in tracked:
        s.assert_and_track(f, lab)
    r = s.check()
    if r == _z.sat:
        m = s.model()
        return 'sat', {str(d): str(m[d]) for d in m.decls()}
    return str(r), sorted(str(c) for c in s.unsat_core())


def empty_band(lo, hi, lo_strict=False, hi_strict=False, sort='real'):
    """A single printed band 'lo..hi' (both bounds binding): returns (result, core) for 'some amount x satisfies both'.
    unsat = no amount can satisfy the band as printed (inverted or empty floor/ceiling)."""
    x = _z.Real('x') if sort == 'real' else _z.Int('x')
    return satisfiable_with_core([('floor', x > lo if lo_strict else x >= lo), ('ceiling', x < hi if hi_strict else x <= hi)])

def floor_stage_xor(numer, denom, threshold):
    """Difference at an integer lower bound, exact ratio vs ratio floored first.
    Integer Z3 terms, assume denom > 0. For an outer floor by d > 0 take
    threshold = k*d, or prove for unrestricted threshold to cover all k,d.
    Used by rd013 (annual percentage to daily cent cap)."""
    import z3 as z
    return z.Xor(numer >= threshold * denom, numer / denom >= threshold)


# ---------------------------------------------------------------------------
# verify-ranges (RDZ3-C, 19 Dec 2026): ONE general check per numeric pattern, all memoised through check_sat.
#   band_nonempty  (a) a range "from lo to hi" / (d) a minimum and a maximum of the same quantity
#   band_cover     (b) a table of bands said to cover a domain: gap (value in no band) / clash (two bands, two outcomes)
#   shares_total   (c) shares / quotas / percentages (exact or ranged) that must add to a stated whole
# Every function returns the solver result plus the least witness; mutate a number and re-call for the mutation test.
# ---------------------------------------------------------------------------
def _rv(v):
    import z3 as _z
    from fractions import Fraction as _F
    f = _F(str(v))
    return _z.RealVal(f.numerator) / _z.RealVal(f.denominator) if f.denominator != 1 else _z.RealVal(f.numerator)

def _in_band(x, lo, hi, lo_strict=False, hi_strict=False):
    import z3 as _z
    c = []
    if lo is not None: c.append(x > _rv(lo) if lo_strict else x >= _rv(lo))
    if hi is not None: c.append(x < _rv(hi) if hi_strict else x <= _rv(hi))
    return _z.And(*c) if c else _z.BoolVal(True)

def band_nonempty(lo, hi, lo_strict=False, hi_strict=False, integer=False, seed=0, job='', tag='', use_memo=True):
    """(a)/(d) Some value x satisfies the floor lo and the ceiling hi (both binding, as printed)?
    Returns (result, witness, core): 'unsat' = the range is empty (inverted range / cap below the minimum);
    core = the two bound labels that clash (from an unsat core)."""
    import z3 as _z
    x = _z.Int('x') if integer else _z.Real('x')
    floor_ = _in_band(x, lo, None, lo_strict); ceil_ = _in_band(x, None, hi, False, hi_strict)
    res, wit = check_sat([floor_, ceil_], show=[x], seed=seed, job=job, tag='band_nonempty|' + tag, use_memo=use_memo)
    core = satisfiable_with_core([('floor', floor_), ('ceiling', ceil_)], seed=seed)[1] if res == 'unsat' else None
    return res, wit, core

def band_cover(bands, dom_lo=None, dom_hi=None, dom_lo_strict=False, dom_hi_strict=False, integer=False, seed=0, job='', tag='', use_memo=True):
    """(b) bands = [(lo, hi, lo_strict, hi_strict, outcome)] (None = unbounded), domain = the range the text says the
    table covers. integer=True: the measured quantity takes whole values only (a one-unit step is then no gap).
    Returns {'gap': (res, least witness), 'clash': [(i, j, res, least witness)]} for every pair with different outcomes.
    gap 'sat' = a value of the domain falls in no band; clash 'sat' = a value falls in two bands with different outcomes."""
    import z3 as _z
    x = _z.Int('x') if integer else _z.Real('x')
    dom = _in_band(x, dom_lo, dom_hi, dom_lo_strict, dom_hi_strict)
    ins = [_in_band(x, b[0], b[1], b[2], b[3]) for b in bands]
    out = {'gap': check_sat([dom, _z.Not(_z.Or(*ins))], show=[x], seed=seed, minimize=[x], job=job, tag='band_cover.gap|' + tag, use_memo=use_memo), 'clash': []}
    for i in range(len(bands)):
        for j in range(i + 1, len(bands)):
            if bands[i][4] != bands[j][4]:
                r = check_sat([dom, ins[i], ins[j]], show=[x], seed=seed, minimize=[x], job=job, tag='band_cover.clash|' + tag, use_memo=use_memo)
                out['clash'].append((i, j) + tuple(r))
    return out

def shares_total(parts, whole, seed=0, job='', tag='', use_memo=True):
    """(c) parts = list of numbers or (lo, hi) pairs (a share stated as a range / 'at least' with hi=None), all >= 0;
    whole = the stated total. Returns (result, witness): 'unsat' = no admissible choice of the shares adds to the whole."""
    import z3 as _z
    vs = [_z.Real('s%d' % i) for i in range(len(parts))]
    A = []
    for v, p in zip(vs, parts):
        if isinstance(p, (tuple, list)): A += [v >= 0, _in_band(v, p[0], p[1])]
        else: A.append(v == _rv(p))
    A.append(_z.Sum(*vs) == _rv(whole))
    return check_sat(A, show=vs, seed=seed, job=job, tag='shares_total|' + tag, use_memo=use_memo)

def digit_vs_ceiling(x):
    """rd021: real minor units x >= 0. Return (increment on next digit >0,
    ceiling, exact disagreement region); verify by refuting XOR with check_sat."""
    import z3 as z
    base = z.ToInt(x)
    digit = z.ToInt(10*x) - 10*base
    return (base + z.If(digit > 0, 1, 0), -z.ToInt(-x),
            z.And(base < x, 10*x < 10*base+1))

def lex_point_checks(weight, point):
    """Return cheaper and exact constraints to certify a lex minimum by UNSAT/SAT (rd007)."""
    import z3
    if len(weight) != len(point) or not weight:
        raise ValueError('need matching non-empty weight and point')
    less, equal = z3.BoolVal(False), z3.BoolVal(True)
    for x, y in zip(weight, point):
        less = z3.Or(less, z3.And(equal, x < y))
        equal = z3.And(equal, x == y)
    return less, equal

def common_or_individual(rows):
    """rd008: rows of persons x ground flags; return (a common ground,
    each has a ground, each covered but no shared ground). Nonempty matrix."""
    import z3 as z
    rows = [tuple(r) for r in rows]
    if not rows or not rows[0] or any(len(r) != len(rows[0]) for r in rows):
        raise ValueError('nonempty rectangular matrix required')
    shared = z.Or(*[z.And(*col) for col in zip(*rows)])
    each = z.And(*[z.Or(*r) for r in rows])
    separate = z.And(each, *[z.Or(*[z.Not(x) for x in col]) for col in zip(*rows)])
    return shared, each, separate

def favorable_window_totals(recent, annual_gains, recent_gains):
    """Common vs itemwise maximum of two windows over any finite payroll (rd023).
    Inputs: sum of recent values; sums of positive annual-minus-recent and
    recent-minus-annual differences respectively. The last return is the gap.
    """
    import z3 as z
    b,c=annual_gains,recent_gains
    return recent+z.If(b>c,b-c,0), recent+b, z.If(b<c,b,c)

def paired_blocks(x, y, width):
    """Z3 Int counts x,y >= 0; positive literal block width. Return separate,
    pooled, carry. pooled - separate equals carry (Euclidean remainders)."""
    import z3
    if type(width) is not int or width <= 0:
        raise ValueError('positive integer block width required')
    return x/width + y/width, (x+y)/width, z3.If(x%width + y%width >= width,1,0)

def nearest_tie_xor(r,d):
    """Nearest up-tie vs down-tie increment, integer remainder 0<=r<d."""
    import z3 as z
    return z.Xor(2*r>=d,2*r>d)

def half_up_split(a,b,den):
    """rd021: nonnegative Int numerators, positive constant denominator.
    Return joint and split rounded totals and exact signed rounding carry."""
    import z3 as z
    def rnd(n): return (2*n+den)/(2*den)
    def rem(n): return (2*n+den)%(2*den)
    residual = rem(a)+rem(b)
    return rnd(a+b),rnd(a)+rnd(b),z.If(residual<den,-1,z.If(residual>=3*den,1,0))

def rd024_restore(v, d):
    """For nonempty integer units v and positive unit scale d, return floor instalments total and total with pooled remainder restoration."""
    paid=sum(x/d for x in v)
    return paid,paid+sum(x%d for x in v)/d

def rd024_best(a,b):
    """Z3 nonnegative Real awards: nearest half-up after maximum vs maximum after nearest half-up."""
    import z3 as z
    def mx(x,y): return z.If(x>=y,x,y)
    def rn(x): return z.ToInt(x+z.RealVal('1/2'))
    return rn(mx(a,b)),mx(rn(a),rn(b))

def end_scope_counts(both, gate_only, need_only):
    """rd053: nonnegative counts of ends by qualification and necessity.
    Return paired, pooled, exact cross-end gap. Unknown/unbounded number of ends."""
    import z3 as z
    paired = both > 0
    pooled = z.And(both + gate_only > 0, both + need_only > 0)
    return paired, pooled, z.And(both == 0, gate_only > 0, need_only > 0)

def rd024_pair_cap(x,y,day,period):
    """Two positive reductions. Half-day test per order vs per line; tenth-period ceiling in both."""
    import z3 as z
    total=x+y
    period_ok=10*total<=period
    return z.And(period_ok,2*total<=day),z.And(period_ok,2*x<=day,2*y<=day)

def indexed_grid_floor(proposal, old, step):
    """Real proposal, Real old, positive integer step. Upward rounding before vs after nondecrease floor; equal for aligned old (rd018 cap/proof.py)."""
    import z3 as z
    up=lambda a: -step*z.ToInt(-a/step)
    floor=lambda a: z.If(a>old,a,old)
    return floor(up(proposal)),up(floor(proposal))

def quota_bridge(base, extra, threshold):
    """rd022: for nonnegative extra, two >= tests and exact gap. For a cap use remaining headroom vs zero."""
    import z3 as z
    deficit = threshold - base
    return base >= threshold, base + extra >= threshold, z.And(deficit > 0, deficit <= extra)


# ---------------------------------------------------------------------------
# Lettered lists (RDZ3-D, 19 Dec 2026): ONE general check for requirement / disqualification lists
#   (polarity slip in one item, "and"/"or" joiner). The printed reading is BUILT FROM THE QUOTED TEXT:
#   parse_lettered_list() extracts the items and the joining word, item_predicate() maps each item to a
#   predicate through a caller vocabulary and applies the item's OWN negation, list_readings() compares
#   the printed list with a repaired one over the whole domain (memoised through check_sat).
# ---------------------------------------------------------------------------
import re as _re

def parse_lettered_list(text, head):
    """(items, joiner) of the lettered list directly after `head` (exactly once in `text`).
    items: [(letter, item text)] for (a),(b),... in order; joiner: 'and' | 'or' | '' = last word of the
    next-to-last item. The last item stops at the next numbered subsection or blank line."""
    if text.count(head) != 1: raise ValueError('head must occur exactly once')
    seg = text[text.index(head) + len(head):]
    out, exp = [], 'a'
    for m in _re.finditer(r'(?:^|\n)[ \t]*\(([a-z]{1,2})\)[ \t]', seg):
        if m.group(1) != exp: break
        out.append(m); exp = chr(ord(exp) + 1)
    if len(out) < 2: raise ValueError('no lettered list after head')
    items = []
    for k, m in enumerate(out):
        t = seg[m.end():(out[k + 1].start() if k + 1 < len(out) else len(seg))]
        if k + 1 == len(out): t = _re.split(r'\n[ \t]*\(\d+[A-Za-z]?\)|\n\s*\n', t)[0]
        items.append((m.group(1), ' '.join(t.split())))
    jw = _re.search(r'\b(and|or)\s*$', items[-2][1], _re.I)
    return items, (jw.group(1).lower() if jw else '')

def item_predicate(item, vocab):
    """One item's text -> Z3 Bool. vocab: [(regex of the item's positive base words, Z3 term)]; exactly one
    entry must match. A 'not'/'never' before or inside the matched words negates the term (the item's own polarity)."""
    hits = [(m, f) for rx, f in vocab for m in [_re.search(rx, item, _re.I)] if m]
    if len(hits) != 1: raise ValueError('item must match exactly one vocabulary entry: %r' % item[:120])
    m, f = hits[0]
    return _z.Not(f) if _re.search(r'\b(?:not|never)\b', item[:m.end()], _re.I) else f

def list_rule(preds, joiner):
    """A list read with its joiner: Or for 'or', And otherwise (cumulative list)."""
    return _z.Or(*preds) if joiner == 'or' else _z.And(*preds)

def list_readings(text, head, vocab, flip=(), joiner=None, domain=(), show=(), minimize=(), seed=0, job='', tag='', use_memo=True):
    """Printed reading of the lettered list after `head` in the quoted `text` versus a repaired reading in which
    the items lettered in `flip` have the opposite polarity and/or the joiner is `joiner`.
    Returns compare_readings_memo(printed, repaired) plus:
      items, joiner_printed, printed, repaired (Z3 terms);
      disjoint   = no case satisfies both readings (UNSAT of domain & printed & repaired);
      forced     = {letter: (res, wit)} for each flipped letter: a case satisfying the printed list but NOT the
                   item as printed (UNSAT = the printed list requires that item of everyone it admits)."""
    items, jp = parse_lettered_list(text, head)
    letters = [l for l, _ in items]
    for l in flip:
        if l not in letters: raise ValueError('no item (%s)' % l)
    preds = [item_predicate(t, vocab) for _, t in items]
    rep = [_z.Not(p) if l in flip else p for (l, _), p in zip(items, preds)]
    printed, repaired = list_rule(preds, jp), list_rule(rep, jp if joiner is None else joiner)
    D = list(domain)
    r = compare_readings_memo(printed, repaired, D, show, minimize, seed, job, tag, use_memo)
    r['disjoint'] = check_sat(D + [printed, repaired], show, seed, (), job, tag + '|both', use_memo)[0] == 'unsat'
    r['forced'] = {l: check_sat(D + [printed, _z.Not(p)], show, seed, (), job, tag + '|forced|' + l, use_memo)
                   for (l, _), p in zip(items, preds) if l in flip}
    r.update(items=items, joiner_printed=jp, printed=printed, repaired=repaired)
    return r

def nested_witnesses(inner, outer_only):
    """Counts for A subset B: require witnesses A and B, distinct or not (rd055)."""
    import z3 as z
    return z.And(inner>=1, inner+outer_only>=2), inner>=1, z.And(inner==1,outer_only==0)

def mixed_pair_gate(common, first, second, bypass=False):
    """rd053: common gate and independent bypass, both vs either, separation criterion."""
    from z3 import And, Or, Not, Xor
    return (And(common, Or(bypass, And(first, second))),
            And(common, Or(bypass, first, second)),
            And(common, Not(bypass), Xor(first, second)))

def half_down_stages(amount, divisor):
    """Real amount and positive integer divisor: final half-down with/without prior whole-unit half-down (rd018)."""
    import z3 as z
    def rnd(x): return -z.ToInt(z.RealVal('1/2')-x)
    return rnd(amount/divisor), rnd(z.ToReal(rnd(amount))/divisor)

def head_effect(head):
    """Effect a list's lead-in gives its items, from its own words: 'disqualifies' ("shall not be qualified",
    "No person shall be eligible ... if", "is disqualified", "ineligible"), 'requires' ("shall not ... unless",
    "only if"), 'qualifies' ("shall be qualified/eligible/entitled ... if", "shall qualify"), or None. (RDZ3-D)"""
    h = ' '.join(head.split())
    if _re.search(r'\b(?:unless|only if|save only if)\b', h, _re.I) and _re.search(r'\b(?:no|not)\b', h, _re.I): return 'requires'
    if _re.search(r'\bdisqualif\w*|\bineligible\b|\b(?:no|not)\b[^.;:]*\b(?:qualif\w*|eligible|entitled)\b', h, _re.I): return 'disqualifies'
    if _re.search(r'\b(?:qualified|qualify|qualifies|eligible|entitled)\b', h, _re.I): return 'qualifies'
    return None

def list_grounds(text, head, vocab):
    """The lettered list after `head` read as grounds: (G, effect, items, joiner) where G = list_rule of the item
    predicates (each item's own polarity applied) and effect = head_effect(head). A list whose effect is
    'disqualifies' disqualifies exactly the cases satisfying G; a 'qualifies' list disqualifies nobody. (RDZ3-D)"""
    items, jp = parse_lettered_list(text, head)
    G = list_rule([item_predicate(t, vocab) for _, t in items], jp)
    return G, head_effect(head), items, jp

def disqualified_by(G, effect):
    """Cases a list with grounds G and effect disqualifies: G for 'disqualifies', Not(G) for 'requires', nobody otherwise."""
    return G if effect == 'disqualifies' else (_z.Not(G) if effect == 'requires' else _z.BoolVal(False))

def rank_conflict(yes,no):
    '''rd060. Nonnegative counts by ascending rank. Return strict, loose,
    and leading conflict. Compare by blocking objections vs first active row.'''
    import z3 as z
    assert len(yes)==len(no)>0
    def passable(extra):
        return z.Or(*[z.And(y>0,*[n==0 for n in no[:i+extra]]) for i,y in enumerate(yes)])
    conflict=z.BoolVal(False)
    for y,n in reversed(list(zip(yes,no))):
        conflict=z.If(y+n>0,z.And(y>0,n>0),conflict)
    return passable(1),passable(0),conflict

def half_up_even_grid(fraction, scale):
    """rd016: real fractional part [0,1), even positive integer scale. Next unit directly vs via nearest subunit; exact gap."""
    import z3 as z
    assert type(scale) is int and scale>0 and scale%2==0
    direct = 2*fraction>=1
    via = 2*z.ToInt(scale*fraction+z.RealVal('1/2'))>=scale
    return direct,via,z.And(2*scale*fraction>=scale-1,2*fraction<1)

def ceiling_pool_gap(total, separate, width):
    """rd061: nonnegative Z3 Int total, sum of individual ceiling block counts,
    positive fixed width. Return pooled blocks, slack, lost blocks and split test.
    Additivity of slack makes this independent of list length."""
    if type(width) is not int or width <= 0:
        raise ValueError('positive integer width required')
    slack = width * separate - total
    return (total + width - 1)/width, slack, slack/width, slack >= width

def proportional_regroup(x, survivors, first, rest):
    """rd062. Exact real shares; 0<x<=survivors, failure blocks >=0.
    Compare pooled redistribution to distributing first, then enlarged rest."""
    def add(v, pool, loss): return v + loss*v/pool
    def step(v): return add(v, survivors+rest, first)
    return add(x, survivors, first+rest), add(step(x), step(survivors), step(rest))

def nearest_grid_minimum(raw, minimum, step):
    """rd062. Real amounts, positive integer step, ties up. Minimum first vs last."""
    import z3 as z
    def floor(v): return z.If(v < minimum, minimum, v)
    def rnd(v): return step*z.ToInt(v/step+z.RealVal('1/2'))
    return rnd(floor(raw)), floor(rnd(raw))

def proviso_scope(gate, first, second, proviso, fallback=False):
    """rd060: common vs first-only restriction on alternatives; exact gap."""
    from z3 import And, Or, Not
    both=And(gate,Or(fallback,And(proviso,Or(first,second))))
    local=And(gate,Or(fallback,And(first,proviso),second))
    gap=And(gate,Not(fallback),second,Not(proviso))
    return both,local,gap

def half_up_odd_grid(total, divisor):
    """rd065: nonnegative Z3 Real, positive odd integer divisor. Direct and staged half-up."""
    import z3 as z
    assert isinstance(divisor, int) and divisor > 0 and divisor % 2
    return (z.ToInt(total/divisor + z.RealVal('1/2')),
            (z.ToInt(total + z.RealVal('1/2')) + divisor//2)/divisor)

def pair_grade_carry(pair_sums, weights):
    """rd063: integer pairs and positive literal weights. Half-up final grade
    changes under prior half-up of each pair mean iff carry is true."""
    import z3
    assert len(pair_sums)==len(weights)>0 and all(type(w)==int and w>0 for w in weights)
    d = sum(weights)
    raw = z3.Sum([w*s for w,s in zip(weights,pair_sums)])
    extra = z3.Sum([w*(s%2) for w,s in zip(weights,pair_sums)])
    return (raw+d)%(2*d)+extra >= 2*d

def net_pair_limit(x,y,k):
    """rd061: signed movements x,y; common nonnegative limit k. Net, gross increases, exact gap."""
    import z3 as z
    return x+y<=k,z.If(x>0,x,0)+z.If(y>0,y,0)<=k,z.And(x+y<=k,z.Or(x>k,y>k))

def integer_uplift_caps(base, num, den, multiplier):
    """Ints >=0, den>0: final integral caps in both orders, premature truncation cap and residue carry test."""
    import z3 as z
    raw = base*num
    return (z.ToInt(z.ToReal(raw)/den*multiplier),
            base*multiplier*num/den, (raw/den)*multiplier,
            (raw % den)*multiplier >= den)

def rounded_branch_cap(raw, tick, scale, threshold, formula, flat, cap):
    """rd064: raw Real, tick Int nearest (both ties), scale and threshold positive ints.
    Return graph, capped raw/rounded gate outputs and exact gap condition."""
    import z3 as z
    clamp = lambda x: z.If(cap < x, cap, x)
    q = z.ToReal(tick)/scale
    graph = z.Abs(2*(scale*raw-tick)) <= 1
    branch = lambda x: clamp(z.If(x < threshold, formula(q), flat))
    at = formula(z.RealVal(threshold))
    gap = z.And(raw < threshold, tick == threshold*scale, at != flat,
                z.Or(cap > at, cap > flat))
    return graph, branch(raw), branch(q), gap

def half_up_residual(total, separate):
    """Exact real total and sum of half-up integer awards. Return pooled, residual carry, disagreement test."""
    import z3 as z
    h=z.RealVal('1/2'); d=total-separate
    return z.ToInt(total+h),z.ToInt(d+h),z.Or(d < -h,d >= h)

def ceiling_or_successor(x):
    """Real cap x -> ceiling, strictly next integer, integral case.
    Exactly on this case the latter permits one more item (rd017 fourth.py)."""
    import z3 as z
    return -z.ToInt(-x), z.ToInt(x)+1, z.IsInt(x)

def ceiling_carry(raw, added):
    """Reals raw, 0<=added<=1: ceiling moves by one iff added exceeds slack. rd063."""
    import z3
    base = -z3.ToInt(-raw)
    return base, -z3.ToInt(-raw-added), added > base-raw

def residual_pair_cap(x,rest,individual,total):
    """Two upper bounds vs residual minimum. rest is the sum of all other awards."""
    import z3 as z
    room=total-rest
    return z.And(x<=individual,x+rest<=total),x<=z.If(individual<room,individual,room)

def reduced_ceiling(base, limit, factor, applies):
    """Nonnegative base, positive limit, reduction 0<factor<1; ceiling before vs after."""
    import z3 as z
    def capped(x): return z.If(z.And(applies,x>limit),limit,x)
    return factor*capped(base),capped(factor*base),z.And(applies,base>limit)

def ceiling_min_pair(x,y):
    """Two reals: ceil of lesser, lesser of ceilings (rd064)."""
    import z3 as z
    a,b=ceiling_or_successor(x)[0],ceiling_or_successor(y)[0]
    return ceiling_or_successor(z.If(x<=y,x,y))[0],z.If(a<=b,a,b)

def floor_limit_orders(value, floor, cap1, cap2):
    """rd063: two upper limits before/after one lower bound, exact gap."""
    from z3 import If
    lo=lambda a,b:If(a<=b,a,b)
    hi=lambda a,b:If(a>=b,a,b)
    cap=lo(cap1,cap2)
    return hi(floor,lo(value,cap)),lo(hi(value,floor),cap),hi(0,floor-cap)

def quota_gap(total, peak, seats, scale):
    """Exact threshold total/(seats*scale); positive gap iff even peak misses.
    Positive integral inputs. Returns signed deficits now and after halving.
    """
    base = peak * seats * scale
    return total - base, total - 2 * base

def floor_deduction(balance, cut):
    """rd063: integer balance, real nonnegative cut. Floor cut or remaining
    balance, clamping at zero. They differ iff fractional cut below balance."""
    import z3 as z
    pos=lambda x:z.If(x>0,x,0)
    return pos(balance-z.ToInt(cut)),pos(z.ToInt(balance-cut)),z.And(cut<balance,cut!=z.ToInt(cut))

def adjacent_caps(coord, boundary, lower, upper, raw):
    """Two closed bands sharing one endpoint, lower <= upper; raw common cap."""
    from z3 import If,And
    lo=If(raw<lower,raw,lower);hi=If(raw<upper,raw,upper)
    return If(coord<=boundary,lo,hi),If(coord<boundary,lo,hi),And(coord==boundary,lower<upper,raw>lower)

def last_quotient_pair(seats, prior, rival_prior, others, votes, rival_votes):
    """Positive divisor tie for final seat: (domain, tie, lower-vote priority,
    recipient rank). Strict priority implies rank <= seats//2 (fo0600z05)."""
    import z3 as z
    domain = z.And(seats > 0, prior >= 0, rival_prior >= 0, others >= 0,
                   prior + rival_prior + others == seats - 1, votes > 0, rival_votes > 0)
    return (domain, votes * (rival_prior + 1) == rival_votes * (prior + 1),
            votes < rival_votes, prior + 1)

def floor_pool_reserve(elect, extra, spare, valid, rivals, wins, tail):
    """Return domain, remaining names, vote slack and quota for a full list.
    More seats than the target via integer quota allowed; tail only out of
    unassigned target seats. fo0600z04: slack >= 2*quota iff <2 of +3 remain.
    Last domain constraint bounds tail (deletion probe)."""
    import z3 as z
    seats = elect + extra
    q = valid / seats
    whole = (valid - rivals) / q
    prior = z.If(wins > whole, wins, whole)
    left = seats + spare - prior - tail
    domain = [elect > 0, extra >= 0, spare >= 0, valid >= seats,
              rivals >= 0, rivals < valid, wins >= 0, wins <= elect,
              tail >= 0, left >= 0, tail <= z.If(prior < seats, seats-prior, 0)]
    return domain, left, valid - seats*q - rivals, q

def balanced_extension(elected, women, nominees, min_w, min_m, w):
    """Two-group extension under exact two-thirds caps. Return domain,
    ordinary floors, balance, smallest possible w and existence test (fo0600z05)."""
    import z3 as z
    domain=z.And(women>=0,women<=elected,nominees>=0,min_w>=0,min_m>=0)
    t=elected+nominees
    floors=z.And(w>=min_w,nominees-w>=min_m)
    caps=z.And(3*(women+w)<=2*t,3*(t-women-w)<=2*t)
    lo=(t+2)/3-women
    first=z.If(min_w>=lo,min_w,lo)
    exists=z.And(first<=nominees-min_m,3*(women+first)<=2*t)
    return domain,floors,caps,first,exists

def venn_slot_match(regions, bits):
    """Distinct-person assignment and subset capacity test for small overlapping pools.
    regions[mask] counts persons eligible exactly for mask; constrain to nonnegative
    integers separately. bits are distinct one-bit slot IDs. Exponential; tested on 3.
    """
    import z3 as z, itertools as it, collections as co
    choices = [[m for m in regions if m & b] for b in bits]
    direct = z.Or(*[z.And(*[regions[m] >= n for m,n in co.Counter(a).items()])
                    for a in it.product(*choices)])
    bounds = z.And(*[sum(v for m,v in regions.items() if m & sum(s)) >= k
                     for k in range(1,len(bits)+1) for s in it.combinations(bits,k)])
    return direct,bounds


# ---------------------------------------------------------------------------
# Printed numbers that must agree (RDZ3-G, 19 Dec 2026): calendar dates, words vs figures. Memoised via check_sat.
# ---------------------------------------------------------------------------
def calendar_valid(d, m, y):
    """Z3 Bool: (d, m, y) Int terms form a Gregorian calendar date (leap rule y%4, y%100, y%400)."""
    import z3 as _z
    leap = _z.And(y % 4 == 0, _z.Or(y % 100 != 0, y % 400 == 0))
    dim = _z.If(m == 2, _z.If(leap, 29, 28), _z.If(_z.Or(m == 4, m == 6, m == 9, m == 11), 30, 31))
    return _z.And(m >= 1, m <= 12, d >= 1, d <= dim)

def printed_date_check(day, month, year, era_lo, era_hi, seed=0, job='', tag='', use_memo=True):
    """A printed date (day, month as numbers; year as printed digits string or int) names a calendar date whose year
    lies in the era [era_lo, era_hi] (the years the provision can mean, e.g. act year - 300 .. act year + 100)?
    Quantified over d, m, y: asserts d, m, y equal the printed values, calendar_valid and the era.
    Returns dict(printed=(res, witness), repairs=[...]) where repairs lists every one-digit repair of the printed
    year (delete one digit / insert one digit) that yields a valid date in the era: the readings a reader could
    supply; none = the printed date names no date at all, one = the intended date is recoverable, several = it is not."""
    import z3 as _z
    d, m, y = _z.Ints('d m y')
    ys = str(year)
    base = [d == int(day), m == int(month), calendar_valid(d, m, y), y >= int(era_lo), y <= int(era_hi)]
    res = check_sat(base + [y == int(ys)], show=[d, m, y], seed=seed, job=job, tag='printed_date|' + tag, use_memo=use_memo)
    # repair space as one Z3 query family: y equals the printed digits with one digit deleted or one digit k inserted at p
    k = _z.Int('k'); cands = []
    for p in range(len(ys)):
        s = ys[:p] + ys[p + 1:]
        if s: cands.append(('del@%d' % p, y == int(s)))
    for p in range(len(ys) + 1):
        hi = int(ys[:p]) if ys[:p] else 0; lo = ys[p:]
        cands.append(('ins@%d' % p, _z.And(k >= 0, k <= 9, y == (hi * 10 + k) * 10 ** len(lo) + (int(lo) if lo else 0))))
    reps = []
    for lab, c in cands:
        r, w = check_sat(base + [c], show=[d, m, y, k], seed=seed, job=job, tag='printed_date.repair|' + lab + '|' + tag, use_memo=use_memo)
        while r == 'sat':
            reps.append((lab, int(w['y'])))
            c = _z.And(c, y != int(w['y']))
            r, w = check_sat(base + [c], show=[d, m, y, k], seed=seed, job=job, tag='printed_date.repair|' + lab + '|' + tag, use_memo=use_memo)
    return dict(printed=res, repairs=sorted(set(reps), key=lambda t: t[1]))

def words_figures_agree(word_readings, figure_readings, seed=0, job='', tag='', use_memo=True):
    """Number written in words beside a figure ('five (8)'): word_readings = every value an admissible parse of the
    words gives (whole phrase and each phrase ending at the figure), figure_readings = every value the figures give
    ('45.00' -> 45; '02' -> 2). Quantified over w, f: SAT iff some reading of the words equals some reading of the
    figures. 'unsat' = no reading reconciles them (the two statements of the quantity disagree)."""
    import z3 as _z
    w, f = _z.Reals('w f')
    A = [_z.Or(*[w == _rv(v) for v in word_readings]) if word_readings else _z.BoolVal(False),
         _z.Or(*[f == _rv(v) for v in figure_readings]) if figure_readings else _z.BoolVal(False), w == f]
    return check_sat(A, show=[w, f], seed=seed, job=job, tag='words_figures|' + tag, use_memo=use_memo)

def equal_accretion_blocks(n, m, a, b, u, v, pooled):
    """z3559: n>0 survivors, m>0 later losses. Equal increments u then v
    versus one pooled increment. Inputs exact real terms, no rounding."""
    return [(n+m)*u == a, n*v == b+m*u, n*pooled == a+b]


# ---------------------------------------------------------------------------
# Dead reference on a dated history (RDZ3-H, 19 Dec 2026). Memoised via check_sat.
# ---------------------------------------------------------------------------
def day_number(iso):
    """'YYYY-MM-DD' -> proleptic Gregorian day number (int), the unit of reference_dead_window."""
    import datetime as _dt
    return _dt.date.fromisoformat(str(iso)[:10]).toordinal()

def reference_dead_window(ref_from, ref_to, tgt_from, tgt_to, tgt_to_max=None, seed=0, job='', tag='', use_memo=True):
    """Does a reference outlive its target? Day numbers (day_number). The referring text says what it says on every day of
    [ref_from, ref_to] (ref_to None = open). The target (act or provision) is in force on [tgt_from, tgt_to): tgt_from None =
    in force from before ref_from; tgt_to None = never ended; tgt_to may be left free (pass tgt_to='free') with an upper bound
    tgt_to_max (the target is known repealed on or before that day, e.g. a consolidation showing it as repealed).
    Quantified over the day t (and a free end): SAT iff some day the referring text is in force while the target is not;
    the witness minimises t (first day the reference is dead). UNSAT = the target exists on every day the text refers to it."""
    import z3 as _z
    t, e = _z.Ints('t tgt_end')
    A = [t >= int(ref_from)]
    if ref_to is not None: A.append(t <= int(ref_to))
    gone = []
    if tgt_from is not None: gone.append(t < int(tgt_from))
    if tgt_to == 'free':
        # the end is only bounded: the reference must be dead whatever the end is. Negation: some admissible end e <= max
        # such that every day of the window precedes it. UNSAT of the negation -> dead for every end; witness at e = max.
        win = [t >= int(ref_from)] + ([t <= int(ref_to)] if ref_to is not None else [])
        neg = [e <= int(tgt_to_max)] + ([e >= int(tgt_from)] if tgt_from is not None else []) + [_z.ForAll([t], _z.Implies(_z.And(*win), t < e))]
        r, w = check_sat(neg, show=[e], seed=seed, job=job, tag='reference_dead_window.free_neg|' + tag, use_memo=use_memo)
        if r != 'unsat': return ('unsat' if r == 'sat' else r), dict(counter_end=w)
        A.append(e == int(tgt_to_max)); gone.append(t >= e)
    elif tgt_to is not None:
        A.append(e == int(tgt_to)); gone.append(t >= e)
    A.append(_z.Or(*gone) if gone else _z.BoolVal(False))
    return check_sat(A, show=[t, e], minimize=[t], seed=seed, job=job, tag='reference_dead_window|' + tag, use_memo=use_memo)

def reference_dead_mutations(ref_from, ref_to, tgt_from, tgt_to, tgt_to_max=None, job='', tag=''):
    """Mutation test for reference_dead_window: the same check must turn UNSAT when the target is made to outlive the
    referring window (tgt_to -> None, and tgt_to -> one day after the window) and stay SAT/UNSAT as given otherwise.
    Returns dict(mutant -> result)."""
    hi = int(ref_to if ref_to is not None else ref_from) + 1
    m = {}
    m['target_never_ends'] = reference_dead_window(ref_from, ref_to, tgt_from, None, job=job, tag='mut1|' + tag)[0]
    m['target_ends_after_window'] = reference_dead_window(ref_from, ref_to if ref_to is not None else ref_from, tgt_from, hi, job=job, tag='mut2|' + tag)[0]
    return m

def tick_sum_round(ticks, scale):
    """Nonempty sequence of Int ticks, positive integer ticks/unit: nearest (ties up) per term vs total, returned in ticks."""
    import z3 as z
    assert ticks and isinstance(scale,int) and scale>0
    # exact integer floor((2*ticks+1)/2), equivalent to nearest in ticks
    def nearest(t): return (2*t+1)/2
    return z.Sum([nearest(t) for t in ticks]), nearest(z.Sum(ticks))

def saturated_combine(x,y,limit):
    """For nonnegative inputs and common limit: binary tree induction step (rd069)."""
    import z3 as z
    def clip(t): return z.If(t>limit,limit,t)
    early=clip(x)+clip(y)
    return clip(early),clip(x+y),early

def short_unit_days(total, width):
    """Nonnegative Real total, whole block width: minimum one positive unit vs all started units, then block ceilings (rd072)."""
    import z3 as z
    assert isinstance(width,int) and width>0
    up=lambda x: ceiling_or_successor(x)[0]
    small=z.If(z.And(total>0,total<1),z.RealVal(1),total)/width
    full=z.ToReal(up(total))/width
    return small,full,up(small),up(full)

def ordered_field_pair(widths, minima, capacity, prefix='layout'):
    """Two printed rows of indivisible fragments; can their boundary share a field?
    Return geometry, occupancy constraints, collision, slot variables. Ordered slots
    may skip arbitrarily; merging adjacent fragments is allowed. Caller attests
    semantic occupancy bounds, not just visually wide spaces. z3s-z3372-190720.
    """
    import z3 as z
    assert len(widths)==len(minima)==2 and min(widths)>0 and capacity>0
    rows=[[z.Int(f'{prefix}_{i}_{j}') for j in range(n)] for i,n in enumerate(widths)]
    base=[];occ=[]
    for row,m in zip(rows,minima):
        base.extend([0<=row[0],row[-1]<capacity])
        edges=list(zip(row,row[1:]))
        base.extend(a<=b for a,b in edges)
        occ.append(1+sum(z.If(a<b,1,0) for a,b in edges)>=m)
    return base,occ,rows[0][-1]==rows[1][0],rows[0]+rows[1]


# ---------------------------------------------------------------------------
# Wrong reference "no sibling" (RDZ3-H, 19 Dec 2026): does the unit a reference names exist among the referring unit's siblings?
# ---------------------------------------------------------------------------
_SUFFIX = {'': 0, 'bis': 2, 'ter': 3, 'quater': 4, 'quinquies': 5, 'sexies': 6, 'a': 1, 'b': 2, 'c': 3, 'd': 4}
def label_code(label):
    """'7' -> 700, '5-bis' -> 502, '3A' -> 301: one integer per printed label so labels compare in Z3."""
    import re as _re
    m = _re.match(r'\(?(\d+)\)?[\s-]*([a-z]*)', str(label).strip().lower())
    return int(m.group(1)) * 100 + _SUFFIX.get(m.group(2), 90)

def cited_label_exists(cited, labels, seed=0, job='', tag='', use_memo=True):
    """Quantified over the index i of the referring unit's sibling labels (as printed in a dated text): SAT iff some
    sibling carries the cited label. UNSAT = the reference names a unit the text does not have on that date."""
    import z3 as _z
    i, c = _z.Ints('i cited')
    codes = [label_code(l) for l in labels]
    A = [c == label_code(cited), i >= 0, i < len(codes), _z.Or(*[_z.And(i == n, c == v) for n, v in enumerate(codes)]) if codes else _z.BoolVal(False)]
    return check_sat(A, show=[i, c], seed=seed, job=job, tag='cited_label_exists|' + tag, use_memo=use_memo)


# ---------------------------------------------------------------------------
# List numbering (RDZ3-J, 19 Dec 2026): do two items directly under one parent carry the same printed label?
# ---------------------------------------------------------------------------
_ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
def list_label_norm(label):
    """Printed list label -> canonical string: brackets, dots, closing marks, spaces and case dropped ("(4)", "4.", "4)" -> "4"; "(ii)" -> "ii")."""
    import re as _re
    s = str(label).strip().lower()
    s = _re.sub(r"^[\s(\[§]+|[\s)\].:\-–—º°]+$", "", s)
    return _re.sub(r"\s+", "", s)

def list_label_code(label):
    """Canonical label -> one integer (same label -> same integer, different label -> different integer): a base-37 reading
    of the canonical string (digits, latin letters; anything else folded through its code point), so labels compare in Z3."""
    n = 0
    for ch in list_label_norm(label):
        v = int(ch) + 1 if ch.isdigit() else (ord(ch) - 86 if "a" <= ch <= "z" else 37 + (ord(ch) % 997))
        n = n * 1100 + v
    return n

def list_duplicate_label(items, label=None, seed=0, job="", tag="", use_memo=True):
    """items = [(parent_id, printed_label)] for every item of a dated text in reading order. Quantified over the item
    indices i < j: SAT iff two items under ONE parent carry the same label (witness i, j); UNSAT = within each parent
    every label is distinct. parent_id separates nested or separate lists, so a repeated label in another list is no hit."""
    import z3 as _z
    i, j = _z.Ints("i j")
    P = _z.Function("parent", _z.IntSort(), _z.IntSort()); L = _z.Function("label", _z.IntSort(), _z.IntSort())
    pids = {}
    A = [i >= 0, j > i, j < len(items)]
    for n, (p, l) in enumerate(items):
        A += [P(n) == pids.setdefault(str(p), len(pids)), L(n) == list_label_code(l)]
    A += [P(i) == P(j), L(i) == L(j)]
    if label is not None: A.append(L(i) == list_label_code(label))  # only a repeat of this printed label
    return check_sat(A, show=[i, j], seed=seed, job=job, tag="list_duplicate_label|" + tag, use_memo=use_memo)

def list_duplicate_mutations(items, label=None, job="", tag=""):
    """Mutation test of list_duplicate_label: (a) the given items; (b) every repeated label under a parent relabelled to a
    fresh label (must be UNSAT); (c) if no repeat, the last item of the longest list given its predecessor label (must be SAT)."""
    from collections import defaultdict as _dd
    base = list_duplicate_label(items, label=label, job=job, tag=tag)
    seen = _dd(set); fixed = []
    for n, (p, l) in enumerate(items):
        k = list_label_norm(l)
        fixed.append((p, l if k not in seen[p] else "zz%d" % n)); seen[p].add(k)
    groups = _dd(list)
    for n, (p, l) in enumerate(items): groups[p].append(n)
    planted = list(items)
    g = max(groups.values(), key=len) if groups else []
    if len(g) >= 2: planted[g[-1]] = (items[g[-1]][0], items[g[-2]][1])
    return dict(given=base, relabelled=list_duplicate_label(fixed, label=label, job=job, tag=tag + "|mut-fix"),
                planted=list_duplicate_label(planted, job=job, tag=tag + "|mut-plant") if len(g) >= 2 else None)

def protected_spill(x,y,a,b):
    """Nonnegative demands x,y and reserves a,b. Return x paid by initial share,
    share plus unused y room, and residual after protecting y. Swap for y (rd071)."""
    import z3 as z
    low=lambda u,v:z.If(u<v,u,v)
    first=low(x,a); held=low(y,b)
    return first,first+low(x-first,b-held),low(x,a+b-held)


# ---- corrigendum check (IMPROVER #14-#18, 19 Dec 2026) ----
def corrigendum_cures(ref, published, corrected, domain=(), show=(), job='', tag='', use_memo=True):
    """Language-version divergence vs a published corrigendum. ref, published, corrected: Z3 Bools over the
    same variables (reference version, the language version as first published, the same version as the
    corrigendum says it must read). Returns dict(diverged, cured, published_cmp, corrected_cmp):
      diverged <=> published not equivalent to ref (witnesses in published_cmp strict_only/loose_only);
      cured    <=> corrected equivalent to ref over the whole domain (both differences UNSAT)."""
    p = compare_readings_memo(ref, published, domain, show, job=job, tag=tag + '|published', use_memo=use_memo)
    c = compare_readings_memo(ref, corrected, domain, show, job=job, tag=tag + '|corrected', use_memo=use_memo)
    return dict(diverged=not p['equivalent'], cured=c['equivalent'], published_cmp=p, corrected_cmp=c)

def proportional_slot_capacity(local, total, slots, units):
    """Positive total, integer populations: ceiling quota graph, distinct local capacity.
    z3532: for positive units each local capacity equals local if total < units,
    slots otherwise; aggregate capacity >= min(total,units) by prefix induction.
    """
    import z3 as z
    return ((slots-1)*total < units*local, units*local <= slots*total), z.If(slots<local, slots, local)

def overhang_conservation(n=6, seats=169, direct=150, job='', use_memo=True):
    """Compensatory seats after overhang removal (NO valgloven 11-7(3)-(5), Grunnloven 59 shape):
    n gated parties, others' direct seats N held out; removed parties' votes and seats held out; at the fixed
    point every kept party has entitlement >= direct. Returns dict: conserved (sum of kept E-D == seats-direct
    always: UNSAT of negation), nonempty (some party kept whenever n>0: UNSAT of all removed). (IMPROVER #21)"""
    D = [_z.Int('D%d' % i) for i in range(n)]; E = [_z.Int('E%d' % i) for i in range(n)]
    R = [_z.Bool('R%d' % i) for i in range(n)]; N = _z.Int('N')
    base = [N >= 0, N <= direct, _z.Sum(D) == direct - N] + [d >= 0 for d in D] + [e >= 0 for e in E]
    base += [_z.Sum([_z.If(R[i], 0, E[i]) for i in range(n)]) == seats - N - _z.Sum([_z.If(R[i], D[i], 0) for i in range(n)])]
    base += [_z.Implies(_z.Not(R[i]), E[i] >= D[i]) for i in range(n)]
    C = _z.Sum([_z.If(R[i], 0, E[i] - D[i]) for i in range(n)])
    a = check_sat(base + [C != seats - direct], job=job, tag='overhang_conservation|sum', use_memo=use_memo)
    b = check_sat(base + [_z.And(R)], job=job, tag='overhang_conservation|allremoved', use_memo=use_memo)
    return dict(conserved=a[0] == "unsat",
                nonempty=b[0] == "unsat", raw=(a, b))

def closed_pair_roster(prefix):
    """Two exhaustive classes of people with arbitrary overlap: domain, Venn atoms,
    first count, second count, distinct total. No finite universe cutoff (z3576)."""
    from z3 import Int
    x,y,z = [Int(prefix+'_'+a) for a in ('firstOnly','secondOnly','both')]
    return [x>=0,y>=0,z>=0], [x,y,z], x+z,y+z,x+y+z

def undominated_awards(active, amounts, precedes, use_max=True):
    """z3320: all active maxima surviving explicit equal-value precedence.
    precedes(j,i) is a symbolic strict preference over tied options, not
    necessarily total. No implicit tie breaker. use_max=False drops only
    the higher-amount rule. Returns a Boolean expression per option.
    """
    import z3 as z
    assert len(active)==len(amounts)>0
    return [z.And(a,*[z.Not(z.And(b,z.Or(z.And(use_max,amounts[j]>amounts[i]),
            z.And(amounts[j]==amounts[i],precedes(j,i)))))
            for j,b in enumerate(active) if j!=i]) for i,a in enumerate(active)]

def equal_head_steps(k,n,a,b,p,u,v,carry=True):
    """z3320: k final heads, n later departures, failed sums a then b.
    Real nonnegative amounts, k,n positive. Constrain pooled increment p
    and sequential increments u,v. carry=False omits later heads' gains."""
    return [k*p==a+b, (k+n)*u==a, k*v==b+(n*u if carry else 0)]

def historical_title_roles(prefix, positions, hinge, labels, flagged, event, floor):
    """Two-name repeal title (z3621). Return base, order, time, fault, terms.
    Caller establishes one head before passive hinge, one patient after it;
    event=(repealer, repealed, effect day, application day), labels injective.
    No conclusion about other mentions or currency of the head today."""
    import z3 as z
    h,p,t=z.Ints(' '.join(prefix+x for x in ('head','patient','day')))
    use=z.Bool(prefix+'authority')
    def at(xs,i): return z.If(i==0,xs[0],xs[1])
    a,b,e,d=event
    base=z.And(h>=0,h<2,p>=0,p<2,h!=p,t>=1)
    grammar=z.And(at(positions,h)<hinge,hinge<at(positions,p))
    fault=z.Or(z.And(use,at(labels,h)==flagged),at(labels,h)!=a,
               at(labels,p)!=b,t<e,t<d)
    return base,grammar,t>=floor,fault,(h,p,t,use)


# ---------------------------------------------------------------------------
# Guaranteed seats in a fixed total (RDZ3-O, 19 Dec 2026). A body of `total` seats, `reserved` of them held for others,
# where EVERY qualifying group (party, district, school, college ...) is guaranteed >= `minimum` seats. ONE general check,
# quantified over the number k of qualifying groups SYMBOLICALLY (no vector length is fixed): seat shares x(j) and prefix
# sums P(j) are uninterpreted functions; the lower bound P(i) >= minimum*i is proved by induction (step = UNSAT of its
# negation for every i >= 0), the explicit split by its own induction. k ranges over what the law allows (k_lo, k_hi,
# k_extra(k) -> list of extra Z3 constraints). guaranteed_split_explicit() is a concrete cross-check for one k.
# Every query goes through check_sat (memoised; use_memo=False re-solves for replay).
# ---------------------------------------------------------------------------
def _gs_allowed(k, k_lo, k_hi, k_extra):
    c = [k >= k_lo]
    if k_hi is not None: c.append(k <= k_hi)
    if k_extra: c += list(k_extra(k))
    return c

def guaranteed_seats(total, minimum=1, reserved=0, k_lo=1, k_hi=None, k_extra=None, exact=True, job='', tag='', use_memo=True):
    """total, minimum, reserved: ints (or Z3 ints). exact=True: the qualifying groups share exactly total-reserved seats;
    False: at most that many. Returns dict:
      step   'unsat' = P(i) >= minimum*i  ->  P(i+1) >= minimum*(i+1) for every i >= 0 (with P(0) = 0: lower bound for every k)
      over   'unsat' = no allowed k with minimum*k > total-reserved has a split (given the induction lemma)
      within 'unsat' = for every allowed k with minimum*k <= total-reserved the explicit split x(1) = A-minimum*(k-1),
                       x(j) = minimum (2 <= j <= k) meets every guarantee and sums to A (its prefix sums by induction)
      first_k (result, witness) least allowed k with no possible split ('unsat' = the law's range never makes it impossible)
    """
    import z3 as _z
    p = 'gs_' + (tag or 'x') + '_'
    x = _z.Function(p + 'x', _z.IntSort(), _z.IntSort()); P = _z.Function(p + 'P', _z.IntSort(), _z.IntSort())
    i, j, k = _z.Ints(p + 'i ' + p + 'j ' + p + 'k'); A = total - reserved; m = minimum; out = {}
    # induction step of the lower bound (base P(0) = 0 >= 0 is the definition of an empty sum)
    out['step'] = check_sat([i >= 0, P(i) >= m * i, x(i + 1) >= m, P(i + 1) == P(i) + x(i + 1), _z.Not(P(i + 1) >= m * (i + 1))],
                            job=job, tag='guaranteed_seats|step|' + tag, use_memo=use_memo)[0]
    share = (P(k) == A) if exact else (P(k) <= A)
    out['over'] = check_sat(_gs_allowed(k, k_lo, k_hi, k_extra) + [m * k > A, share, P(k) >= m * k],
                            job=job, tag='guaranteed_seats|over|' + tag, use_memo=use_memo)[0]
    # explicit split for 1 <= k, m*k <= A: closed-form prefix sums Q(j) = A - m*(k-1) + m*(j-1) (j >= 1), Q(0) = 0
    Q = lambda t: _z.If(t == 0, 0, A - m * (k - 1) + m * (t - 1))
    X = lambda t: _z.If(t == 1, A - m * (k - 1), m)
    ok = _z.And(X(1) >= m, Q(1) == Q(0) + X(1), Q(k) == A if exact else Q(k) <= A,
                _z.Implies(_z.And(j >= 1, j < k), _z.And(Q(j + 1) == Q(j) + X(j + 1), X(j + 1) >= m)))
    out['within'] = check_sat(_gs_allowed(k, k_lo, k_hi, k_extra) + [k >= 1, j >= 1, m * k <= A, _z.Not(ok)],
                              job=job, tag='guaranteed_seats|within|' + tag, use_memo=use_memo)[0]
    out['first_k'] = check_sat(_gs_allowed(k, k_lo, k_hi, k_extra) + [m * k > A], show=[k], minimize=[k],
                               job=job, tag='guaranteed_seats|first|' + tag, use_memo=use_memo)
    return out

def guaranteed_split_explicit(total, k, minimum=1, reserved=0, exact=True, job='', tag='', use_memo=True):
    """Concrete cross-check: k explicit seat shares x_1..x_k >= minimum summing to total-reserved (or <= if not exact).
    'sat' = a split exists (witness), 'unsat' = impossible."""
    import z3 as _z
    x = _z.IntVector('gse_' + (tag or 'x') + '_%d' % k, k); A = total - reserved
    c = [v >= minimum for v in x] + [(_z.Sum(x) == A) if exact else (_z.Sum(x) <= A)]
    return check_sat(c, show=x, job=job, tag='guaranteed_split_explicit|%s|%d' % (tag, k), use_memo=use_memo)

def guaranteed_seats_mutations(total, minimum=1, reserved=0, k_lo=1, k_hi=None, k_extra=None, exact=True, job='', tag='', use_memo=True):
    """Mutation test: the check must react when the law is changed. (a) one more seat: first_k moves up by one block;
    (b) no guarantee (minimum 0): never impossible; (c) the law caps k at the seats it guarantees: never impossible."""
    A = total - reserved
    cap = A // minimum if minimum > 0 else None
    return {'plus_one_seat': guaranteed_seats(total + 1, minimum, reserved, k_lo, k_hi, k_extra, exact, job, tag + '|m+1', use_memo),
            'no_minimum': guaranteed_seats(total, 0, reserved, k_lo, k_hi, k_extra, exact, job, tag + '|m0', use_memo),
            'k_capped': guaranteed_seats(total, minimum, reserved, k_lo, cap if k_hi is None else min(k_hi, cap), k_extra, exact, job, tag + '|cap', use_memo)}

def dhondt_outcome(votes, h, S, strict=False):
    """MODULAR (from RDZ3-N orf_g_20.py): d'Hondt outcome h of S seats for CONCRETE vote counts: sum h = S, h >= 0 and
    votes_i*h_j <= votes_j*(h_i+1) whenever h_j > 0 (tie-inclusive); strict=True uses < (the outcome is then the unique one)."""
    import z3 as _z
    rel = (lambda a, b: a < b) if strict else (lambda a, b: a <= b)
    return [_z.Sum(h) == S] + [x >= 0 for x in h] + [_z.Implies(h[j] > 0, rel(votes[i] * h[j], votes[j] * (h[i] + 1)))
                                                     for i in range(len(votes)) for j in range(len(votes)) if i != j]

def quota_terms(t, T, S, minimum=1, rounding='any'):
    """A group's count when S seats follow shares t/T of T and every group with t >= 1 gets >= minimum.
    rounding='any': returns (lo, hi) = (max(minimum, floor(S*t/T)), max(minimum, ceil(S*t/T))) (an integer share kept exactly);
    rounding='nearest': returns the single term max(minimum, round-half-up(S*t/T)). 0 for t = 0."""
    import z3 as _z
    mx = lambda a: _z.If(a >= minimum, a, minimum)
    if rounding == 'nearest':
        return _z.If(t >= 1, mx((2 * S * t + T) / (2 * T)), 0)
    return _z.If(t >= 1, mx((S * t) / T), 0), _z.If(t >= 1, mx((S * t + T - 1) / T), 0)

def guaranteed_quota(T, S, minimum=1, K=None, extra=None, rounding='any', seed=0, job='', tag='', use_memo=True):
    """S seats (fixed total) shared in proportion to the groups' t_i of T (sum t = T, t_i >= 0, sorted descending;
    K = max number of groups, default T since each group holds >= 1 of T) with every group with t_i >= 1 guaranteed
    >= minimum. extra(t) -> list of further Z3 constraints on the outcome (e.g. near a real result).
    rounding='any': an outcome is IMPOSSIBLE iff sum lo > S or sum hi < S (integer intervals add up to an integer interval);
    'nearest': the rule's own counts do not total S. Returns {'first': (result, witness) least number of groups with an
    impossible outcome, 'below_first': 'unsat' = none with fewer groups}. Certify a witness with guaranteed_quota_explicit."""
    import z3 as _z
    K = K or T; p = 'gq_' + (tag or 'x') + '_'
    t = _z.IntVector(p + 't', K); groups = _z.Int(p + 'groups')
    base = [groups == _z.Sum([_z.If(v >= 1, 1, 0) for v in t])] + [v >= 0 for v in t] + [_z.Sum(t) == T] + [t[i] >= t[i + 1] for i in range(K - 1)] + (list(extra(t)) if extra else [])
    if rounding == 'nearest':
        bad = _z.Sum([quota_terms(v, T, S, minimum, 'nearest') for v in t]) != S
    else:
        lh = [quota_terms(v, T, S, minimum) for v in t]
        bad = _z.Or(_z.Sum([a for a, b in lh]) > S, _z.Sum([b for a, b in lh]) < S)
    out = {'first': check_sat(base + [bad], show=list(t) + [groups], minimize=[groups], job=job,
                              tag='guaranteed_quota|first|%s|%s' % (rounding, tag), use_memo=use_memo)}
    if out['first'][0] == 'sat':
        g = int(out['first'][1][str(groups)])
        out['below_first'] = check_sat(base + [bad, groups < g], seed=seed, job=job,
                                       tag='guaranteed_quota|below|%s|%s' % (rounding, tag), use_memo=use_memo)[0]
    return out

def guaranteed_quota_explicit(t, T, S, minimum=1, rounding='any', seed=0, job='', tag='', use_memo=True):
    """Concrete certificate for one outcome t (list of ints): explicit counts s_i, floor(S*t_i/T) <= s_i <= ceil(S*t_i/T)
    ('any') or s_i = the rule's nearest count ('nearest'), s_i >= minimum when t_i >= 1, s_i = 0 when t_i = 0, sum s = S.
    'sat' = some distribution meets the rule (witness), 'unsat' = none does."""
    import z3 as _z
    s = _z.IntVector('gqe_' + (tag or 'x') + '_' + '_'.join(map(str, t)), len(t)); c = [_z.Sum(s) == S]
    for v, x in zip(t, s):
        if v == 0: c.append(x == 0); continue
        c.append(x >= minimum)
        if rounding == 'nearest': c.append(x == max(minimum, (2 * S * v + T) // (2 * T)))
        else: c += [x >= (S * v) // T, x <= (S * v + T - 1) // T]   # Python ints: floor and ceiling of S*v/T
    return check_sat(c, show=s, seed=seed, job=job, tag='guaranteed_quota_explicit|%s|%s' % (rounding, tag), use_memo=use_memo)

def amendment_title_window(prefix,positions,first,second,flagged,part,lo,hi,ordinary,delayed,implementation,lagged,start,end):
    """Multi-object title with amendment and repeal lists; one flagged offset.
    Delayed paragraph range, implementing and lagged exceptions to a default
    effect date. Caller supplies mutually exclusive applicability predicates,
    an exclusive end day, and a complete token list (z3596)."""
    import z3 as z
    head,obj,when,impl,lag=z.Ints(' '.join(prefix+x for x in ('head','object','effect','implementation','lagged')))
    base=z.And(z.Or([head==p for p in positions]),z.Or([obj==p for p in positions]),head!=obj,when>0,impl>0,lag>0)
    grammar=z.And(head<first,obj>first,obj<second,obj==flagged)
    schedule=when==z.If(z.And(part>=lo,part<=hi),delayed,z.If(implementation,impl,z.If(lagged,lag,ordinary)))
    bad=z.Or(head==flagged,obj!=flagged,when<start,when>=end)
    return base,grammar,schedule,bad,(head,obj,when)


# ---------------------------------------------------------------------------
# Circularity (RDZ3-Q, 19 Dec 2026): mutual exceptions, procedural loops, self-referential definitions.
# One encoding for every shape: the provisions define unknowns x through themselves, x = F(facts, x),
# optionally with a coherence constraint C(x) (e.g. the act cannot both grant and refuse). Over ALL
# admissible facts (domain), the rule is determinate iff exactly one x satisfies x = F(facts, x) & C(x).
#   deadlock     : some admissible facts admit NO such x   (the circular rules cannot all be obeyed)
#   indeterminacy: some admissible facts admit TWO distinct x (the text does not decide; witness = question)
# Bool/finite unknowns are decided by Z3 exactly; Int/Real unknowns are decided when Z3 terminates, else
# queue a Lean cell (fixed-point uniqueness / non-existence over N or R).
# ---------------------------------------------------------------------------
def circular_fixpoints(facts, domain, unknowns, F, coherence=None, show=(), minimize=(), seed=0, job='', tag='', use_memo=True):
    """facts: list of Z3 consts (the case). domain: list of Z3 constraints on facts (admissible cases only).
    unknowns: dict name -> Z3 sort (BoolSort(), IntSort(), RealSort()). F: function(facts_env_unused, x: dict
    name->Z3 term) -> dict name->Z3 term (each provision's definition of its unknown, written from the quoted
    words, may read facts and the other unknowns). coherence: function(x) -> Z3 Bool (default True).
    Returns dict(base=(res,wit), deadlock=(res,wit), indeterminate=(res,wit)):
      base          sat  = an admissible case with a fixed point exists (the rules work in ordinary cases);
      deadlock      sat  = witness facts for which NO fixed point exists (proved by ForAll over the unknowns);
      indeterminate sat  = witness facts with two distinct fixed points x1 != x2 (both shown).
    deadlock unsat and indeterminate unsat together = proof that the system is determinate on the whole domain."""
    import z3 as _z
    coh = coherence or (lambda x: _z.BoolVal(True))
    def fresh(sfx):
        return {n: _z.Const('%s__%s' % (n, sfx), s) for n, s in unknowns.items()}
    def fixed(x):
        fx = F(None, x)
        return _z.And(*[x[n] == fx[n] for n in unknowns] + [coh(x)])
    x1, x2, xb = fresh('1'), fresh('2'), fresh('b')
    out = {}
    out['base'] = check_sat(list(domain) + [fixed(x1)], show=list(show) + list(x1.values()), seed=seed, minimize=minimize, job=job, tag=tag + '|circ.base', use_memo=use_memo)
    out['deadlock'] = check_sat(list(domain) + [_z.ForAll(list(xb.values()), _z.Not(fixed(xb)))], show=show, seed=seed, minimize=minimize, job=job, tag=tag + '|circ.dead', use_memo=use_memo)
    differ = _z.Or(*[x1[n] != x2[n] for n in unknowns])
    out['indeterminate'] = check_sat(list(domain) + [fixed(x1), fixed(x2), differ], show=list(show) + list(x1.values()) + list(x2.values()), seed=seed, minimize=minimize, job=job, tag=tag + '|circ.indet', use_memo=use_memo)
    out['determinate'] = out['deadlock'][0] == 'unsat' and out['indeterminate'][0] == 'unsat'
    return out

def mutual_exception(cond_a, cond_b, mode='unless', exclusive=False):
    """Standard shape (a) for circular_fixpoints: provision A applies when cond_a and provision B when cond_b.
    mode 'unless'  : A applies unless B applies; B applies unless A applies (mutual 'except as provided in').
    mode 'override': A applies notwithstanding B and B notwithstanding A (each claims priority);
                     exclusive=True adds the coherence constraint that both cannot apply (contrary outcomes).
    mode 'subject' : A subject to B and B subject to A, read as 'A applies only if B does not', same as unless.
    Returns (unknowns, F, coherence) to pass to circular_fixpoints."""
    import z3 as _z
    U = {'A': _z.BoolSort(), 'B': _z.BoolSort()}
    if mode == 'override':
        F = lambda _f, x: {'A': cond_a, 'B': cond_b}
    else:
        F = lambda _f, x: {'A': _z.And(cond_a, _z.Not(x['B'])), 'B': _z.And(cond_b, _z.Not(x['A']))}
    C = (lambda x: _z.Not(_z.And(x['A'], x['B']))) if exclusive else None
    return U, F, C

def circular_mutations(facts, domain, unknowns, F_variants, coherence=None, show=(), job='', tag=''):
    """Mutation test: F_variants = {label: F'} where each F' removes or breaks the decisive circular clause
    (e.g. delete 'unless B', add the tie-break). The fault must vanish: every variant must be determinate.
    Returns {label: (deadlock result, indeterminate result, determinate bool)}."""
    res = {}
    for lab, Fv in F_variants.items():
        cv = Fv[1] if isinstance(Fv, tuple) else coherence
        Fv = Fv[0] if isinstance(Fv, tuple) else Fv
        o = circular_fixpoints(facts, domain, unknowns, Fv, coherence=cv, show=show, job=job, tag=tag + '|mut.' + lab, use_memo=False)
        res[lab] = (o['deadlock'][0], o['indeterminate'][0], o['determinate'])
    return res

def sainte_lague_outcome(votes, h, S):
    """Positive strengths and integer seat variables h: every Sainte-Laguë outcome including ties.
    Largest unawarded odd quotient cannot exceed any smallest awarded quotient. Used by rdz3p-by-bayrg6."""
    import z3 as _z
    assert len(votes)==len(h)>0
    return ([_z.Sum(h)==S]+[x>=0 for x in h]+[v>0 for v in votes]+
            [_z.Implies(y>0, a*(2*y-1)<=b*(2*x+1))
             for a,x in zip(votes,h) for b,y in zip(votes,h)])
