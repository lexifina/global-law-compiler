"""Boards whose stated size does not match the members the law gives them. One person may hold several roles."""
from itertools import count
import z3
from claim import always, check, control, done

_n = count()


def people(roles):
    """How many people hold each mix of the roles; returns the variables, the number per role and the number of people."""
    k = next(_n); mix = [z3.Int(f'mix{k}_{m}') for m in range(1, 2 ** len(roles))]
    per = {r: z3.Sum([v for m, v in enumerate(mix, 1) if m >> i & 1]) for i, r in enumerate(roles)}
    return [v >= 0 for v in mix], per, z3.Sum(mix)


def too_small(stated, quotas, note=''):
    """quotas: {role: (least, most)}. The board can have any size up to the sum of the quotas, whatever roles overlap, and
    the stated size is above it."""
    facts, per, total = people(quotas); limits = [z3.And(per[r] >= a, per[r] <= b) for r, (a, b) in quotas.items()]
    top, low = sum(b for a, b in quotas.values()), max(a for a, b in quotas.values())
    q = {r: z3.Int('quota_' + str(i)) for i, r in enumerate(quotas)}
    always('for all quotas: people never outnumber the seats their roles give', total <= z3.Sum(list(q.values())), facts, [per[r] <= q[r] for r in q])
    check(f'{note}no board of {stated}', 'unsat', facts, limits, total == stated)
    always(f'{note}the board has {low} to {top} members', z3.And(total >= low, total <= top), facts, limits)
    check(f'{note}{top} is reached when nobody holds two roles', 'sat', facts, limits, total == top)
    control(f'{note}a stated size of {top}', 'sat', facts, limits, total == top)
    for r in quotas:
        others = [z3.And(per[o] >= a, per[o] <= b) for o, (a, b) in quotas.items() if o != r]
        control(f'{note}without the limit on "{r}", {stated} can be reached', 'sat', facts, others, total == stated)


def sizes(quotas):
    """Exactly which totals a group with these numbers per role can have: every whole number from the largest quota to
    their sum. Proved step by step for any number of roles; returns (smallest, largest)."""
    a, b, g, u, t = z3.Ints('a b g u t')
    step = z3.Exists([u], z3.And(a <= u, u <= b, u <= t, g <= t, t <= u + g))
    always('adding a role of g people to a group of a to b people gives every total from the larger of a and g to b + g, and no other',
           step == z3.And(t >= a, t >= g, t <= b + g), a >= 0, b >= a, g >= 0)
    return max(quotas), sum(quotas)
