# proof-id: pf-05c1c5a31ab1
"""IMPROVER #14-#18 (19 Dec 2026): five counted EU language differences vs published corrigenda.
For each: reference reading (EN or DE), language version as first published, same version as corrected.
Re-solves (use_memo=False) and also checks each minimal pair at its separating witness."""
import sys, os, json
pass  # a local setup line (host or path) is not published
import z3
from wll_z3 import corrigendum_cures
R = z3.Real
V = lambda x: z3.RealVal(str(x))
out = {}
def run(n, ref, pub, cor, dom, show, pairs):
    r = corrigendum_cures(ref, pub, cor, dom, show, job='IMPROVER-%d' % n, tag='imp%d' % n, use_memo=False)
    rows = []
    for name, subst in pairs:
        ev = lambda f: z3.is_true(z3.simplify(z3.substitute(f, *subst)))
        rows.append(dict(case=name, ref=ev(ref), published=ev(pub), corrected=ev(cor)))
    pc = r['published_cmp']; cc = r['corrected_cmp']
    out[n] = dict(diverged=r['diverged'], cured=r['cured'],
                  published_ref_only=pc['strict_only'], published_only=pc['loose_only'],
                  corrected_ref_only=cc['strict_only'][0], corrected_only=cc['loose_only'][0], pairs=rows)
    print(n, json.dumps(out[n], ensure_ascii=False))

# 14 FI 261/2004 art 5(1)(c)(iii): no compensation if notified <7 days AND offered re-routing departing
# no more than 1 h before AND arriving less than 2 h after. e = hours earlier than scheduled departure
# (negative = later), l = hours later than scheduled arrival, notice = days.
e, l, nd = R('early_h'), R('late_h'), R('notice_days')
n_ = nd < 7; d_ = e <= 1; a_ = l < 2
run(14, z3.And(n_, d_, a_), z3.And(n_, z3.Or(d_, a_)), z3.And(n_, d_, a_), [nd >= 0], [e, l, nd],
    [('depart on time, arrive 3 h late, 3 days notice', [(e, V(0)), (l, V(3)), (nd, V(3))]),
     ('depart 2 h early, arrive 1 h late', [(e, V(2)), (l, V(1)), (nd, V(3))]),
     ('depart on time, arrive 1 h late', [(e, V(0)), (l, V(1)), (nd, V(3))])])

# 15 RO 261/2004 art 5(1)(c)(iii): published 'sa plece cel tarziu cu o ora inainte' = departs at the
# latest one hour before (e >= 1); corrected 'cu cel mult o ora inainte' = e <= 1 (EN).
run(15, z3.And(n_, e <= 1, a_), z3.And(n_, e >= 1, a_), z3.And(n_, e <= 1, a_), [nd >= 0], [e, l, nd],
    [('on-time departure, 1 h late arrival', [(e, V(0)), (l, V(1)), (nd, V(3))]),
     ('exactly 1 h early', [(e, V(1)), (l, V(1)), (nd, V(3))]),
     ('2 h early', [(e, V(2)), (l, V(1)), (nd, V(3))])])

# 16 RO 2016/680 art 30(1) 2nd sentence: reasons for delay required iff notification NOT within 72 h
# (t = hours after becoming aware). Published RO: required when made within 72 h.
t = R('hours_after_aware')
run(16, t > 72, t <= 72, z3.Not(t <= 72), [t >= 0], [t],
    [('notified after 10 h', [(t, V(10))]), ('after exactly 72 h', [(t, V(72))]),
     ('after 80 h', [(t, V(80))])])

# 17 ES 2009/110 art 11(4)(c): redemption fee may be charged where redemption is requested more than
# one year AFTER termination (r - end > 1 year). Published ES: more than a year BEFORE termination.
rq, en = R('request_year'), R('end_year')
run(17, rq - en > 1, en - rq > 1, rq - en > 1, [], [rq, en],
    [('request 2 years after termination', [(rq, V(2)), (en, V(0))]),
     ('request 2 years before termination', [(rq, V(0)), (en, V(2))]),
     ('request 6 months after termination', [(rq, V(0.5)), (en, V(0))])])

# 18 NL 2011/65 art 3(5): 'cables' are cables with a rated voltage of less than 250 V (EN, DE, RO).
v = R('rated_volts')
run(18, v < 250, v >= 250, v < 250, [v > 0], [v],
    [('230 V mains extension cable', [(v, V(230))]), ('exactly 250 V', [(v, V(250))]),
     ('400 V', [(v, V(400))])])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'replay14.json'), 'w'), ensure_ascii=False, indent=1)
