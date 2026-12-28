"""Sharing a fixed number of seats: a minimum for everyone, quotient methods and rounding.

The rules are proved for any number of parties; a case of the law then only supplies its numbers.
"""
import z3
from claim import always, check, control, done, equal, fail, number


def minimum_for_all(seats, least=1):
    """`seats` can be shared among k parties with at least `least` each exactly when least * k <= seats, for every k."""
    k, j, total, x, v, i = z3.Ints('k j total x v i')
    always('any number of parties: j of them already need at least j times the minimum (first step)', total >= least * j, j == 0, total == 0)
    always('any number of parties: and one more party adds the minimum (next step)', total + x >= least * (j + 1), j >= 0, total >= least * j, x >= least)
    always(f'so {seats} seats cannot serve k parties when k is above {seats // least}', z3.Not(total == seats), k > seats // least, total >= least * k)
    first = z3.If(i == 0, seats - least * (k - 1), least)
    always(f'and a sharing exists for every k up to {seats // least}: the first takes what is left, the others the minimum',
           z3.And(z3.Implies(z3.And(i >= 0, i < k), first >= least), (seats - least * (k - 1)) + least * (k - 1) == seats), k >= 1, k <= seats // least)
    control('without the minimum, nobody is owed anything', 'sat', k > seats // least, total >= 0 * k, total == seats)
    control('one more seat serves one more party', 'sat', k == seats // least + 1, total >= least * k, total == seats + least)


def dhondt(votes, seats, total):
    """seats is a possible result of the highest quotients votes/1, votes/2, ... for `total` seats, ties allowed either way."""
    n = range(len(votes))
    return [z3.Sum(seats) == total] + [s >= 0 for s in seats] + [z3.Implies(seats[j] > 0, votes[i] * seats[j] <= votes[j] * (seats[i] + 1)) for i in n for j in n]


def sainte_lague(votes, seats, total):
    """The same for the quotients votes/1, votes/3, votes/5, ... (Sainte-Lague, also called Schepers)."""
    n = range(len(votes))
    return [z3.Sum(seats) == total] + [s >= 0 for s in seats] + [z3.Implies(seats[j] > 0, votes[i] * (2 * seats[j] - 1) <= votes[j] * (2 * seats[i] + 1)) for i in n for j in n]


def nearest(votes, divisor):
    """votes / divisor to the nearest whole number; a half is reported as a failure, so the result is the only one."""
    if any(2 * v % divisor == 0 and (2 * v // divisor) % 2 for v in votes): fail('a quotient ends in exactly a half')
    return [(2 * v + divisor) // (2 * divisor) for v in votes]


def largest_surplus(votes, seats, result, quota, tag):
    """`result` is the sharing of `seats` by whole quotas and then the largest surpluses, without ties, where
    quota = votes in all / (seats + 1), one added, fractions dropped (South Africa and others)."""
    n = range(len(votes)); whole, extra, over = (z3.IntVector(f'{tag}_{k}', len(votes)) for k in ('whole', 'extra', 'over'))
    facts = [(quota - 1) * (seats + 1) <= z3.Sum(votes), z3.Sum(votes) < quota * (seats + 1), z3.Sum(result) == seats]
    for i in n:
        facts += [whole[i] >= 0, whole[i] <= seats, extra[i] >= 0, extra[i] <= 1, result[i] == whole[i] + extra[i], over[i] >= 0, over[i] < quota]
        facts += [z3.Implies(whole[i] == a, over[i] == votes[i] - a * quota) for a in range(seats + 1)]
    return facts + [z3.Implies(z3.And(extra[i] == 1, extra[j] == 0), over[i] > over[j]) for i in n for j in n]


def surplus_count(votes, seats):
    """The same by plain arithmetic, to check a witness."""
    quota = sum(votes) // (seats + 1) + 1; got = [v // quota for v in votes]; left = seats - sum(got)
    order = sorted(range(len(votes)), key=lambda i: -(votes[i] % quota))
    if 0 < left < len(votes) and votes[order[left - 1]] % quota == votes[order[left]] % quota: fail('tie')
    for i in order[:left]: got[i] += 1
    return got
