"""Contradictions inside one provision: a table that misses or doubles a value, a date that is not the stated weekday,
a year that cannot be a year, one quantity stated twice. Each function first proves the general rule for all values,
then the case at hand as an instance, then a changed case that must give the opposite answer.
"""
import z3
from claim import always, check, control, done, equal, fail, number

R = z3.RealVal


def below(x, a, inclusive=False): return x <= a if inclusive else x < a
def above(x, a, inclusive=False): return x >= a if inclusive else x > a


def gap(at, unit):
    """Rows 'under at' and 'over at' leave out exactly the value at, whatever at is, and nothing else."""
    a, x = z3.Reals('a x'); at = R(at)
    missed = z3.And(z3.Not(below(x, a)), z3.Not(above(x, a)))
    always('for every limit a, the rows "under a" and "over a" miss x exactly when x = a', missed == (x == a))
    m = check(f'some value is in neither row at {at} {unit}', 'sat', z3.substitute(missed, (a, at)))
    if not z3.is_true(m.eval(x == at)): fail('witness')
    check(f'no other value is missed', 'unsat', z3.substitute(missed, (a, at)), x != at)
    control('with the upper row read as "at least", nothing is missed', 'unsat', a == at, z3.Not(below(x, a)), z3.Not(above(x, a, True)))
    control('with the lower row read as "at most", nothing is missed', 'unsat', a == at, z3.Not(below(x, a, True)), z3.Not(above(x, a)))
    done()


def overlap(at, unit):
    """Rows 'at most at' and 'at least at' both take in exactly the value at."""
    a, x = z3.Reals('a x'); at = R(at)
    both = z3.And(below(x, a, True), above(x, a, True))
    always('for every limit a, the rows "at most a" and "at least a" both take in x exactly when x = a', both == (x == a))
    m = check(f'some value is in both rows at {at} {unit}', 'sat', z3.substitute(both, (a, at)))
    if not z3.is_true(m.eval(x == at)): fail('witness')
    check('no other value is in both', 'unsat', z3.substitute(both, (a, at)), x != at)
    control('with the upper row read as "more than", no value is in both', 'unsat', a == at, below(x, a, True), above(x, a))
    control('with the lower row read as "less than", no value is in both', 'unsat', a == at, below(x, a), above(x, a, True))
    done()


# ---------- the calendar ----------
NAMES = 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()


def leap(y): return z3.And(y % 4 == 0, z3.Or(y % 100 != 0, y % 400 == 0))
def month_length(y, m): return z3.If(m == 2, z3.If(leap(y), 29, 28), z3.If(z3.Or(m == 4, m == 6, m == 9, m == 11), 30, 31))
def before_month(y, m):
    out = z3.IntVal(334)
    for k, n in reversed(list(enumerate([0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304], 1))): out = z3.If(m == k, n, out)
    return out + z3.If(z3.And(m > 2, leap(y)), 1, 0)
def before_year(y): return 365 * (y - 1) + (y - 1) / 4 - (y - 1) / 100 + (y - 1) / 400
def day_number(y, m, d): return before_year(y) + before_month(y, m) + d
def weekday(y, m, d): return (day_number(y, m, d) + 6) % 7          # 0 = Monday; 1 January of year 1 is day 1
def valid(y, m, d): return [y >= 1, m >= 1, m <= 12, d >= 1, d <= month_length(y, m)]


def calendar_laws():
    """day_number counts days for every date of every year, without a bound: each next day adds one."""
    y, m, d = z3.Ints('y m d')
    always('the next day in a month adds one', day_number(y, m, d + 1) == day_number(y, m, d) + 1, valid(y, m, d))
    for k in range(1, 12):
        always(f'the first day of month {k + 1} follows the last day of month {k}',
               day_number(y, z3.IntVal(k + 1), 1) == day_number(y, z3.IntVal(k), month_length(y, z3.IntVal(k))) + 1, y >= 1)
    q, r = z3.Ints('q r')                                               # y = 400q + r keeps the divisions small
    always('1 January follows 31 December', z3.substitute(day_number(y + 1, z3.IntVal(1), 1) == day_number(y, z3.IntVal(12), 31) + 1, (y, 400 * q + r)),
           q >= 0, r >= 1, r <= 400)
    equal('anchor: 1 January 1970 is a Thursday', NAMES[z3.simplify(weekday(*map(z3.IntVal, (1970, 1, 1)))).as_long()], 'Thursday')


def weekday_is_wrong(y, m, d, stated):
    calendar_laws(); Y, M, D, w = z3.Ints('y m d w'); date = [Y == y, M == m, D == d]; s = NAMES.index(stated)
    model = check('the date exists', 'sat', date, valid(Y, M, D), w == weekday(Y, M, D)); real = NAMES[number(model, w)]
    check(f'{y}-{m:02}-{d:02} is a {stated}', 'unsat', date, w == weekday(Y, M, D), w == s)
    check(f'it is a {real} and nothing else', 'unsat', date, weekday(Y, M, D) != NAMES.index(real))
    control(f'the same date stated as {real}', 'sat', date, w == weekday(Y, M, D), w == NAMES.index(real))
    n = z3.Int('n')
    near = check(f'a {stated} within three days', 'sat', date, n >= -3, n <= 3, (day_number(Y, M, D) + n + 6) % 7 == s)
    print(f'   the text says {stated}; the day is {real}, {abs(number(near, n))} day(s) away')
    done()


def not_a_year(written, unit='year'):
    """A number written with k digits lies in 10^(k-1) .. 10^k - 1, so it is never a year of four digits."""
    y, n = z3.Ints('y n'); k = len(written); lo, hi = 10 ** (k - 1), 10 ** k - 1
    always('numbers of 4 digits and numbers of 3 or 5 digits never meet', z3.Not(z3.And(y >= 1000, y <= 9999)), z3.Or(z3.And(y >= 100, y <= 999), z3.And(y >= 10000, y <= 99999)))
    check(f'{written} has {k} digits', 'sat', y == int(written), y >= lo, y <= hi)
    check(f'{written} is a year of four digits', 'unsat', y == int(written), y >= 1000, y <= 9999)
    return y


def differ(a, b, what):
    x, p, q = z3.Ints('x p q')
    always('one quantity has two stated values only if they are equal', p == q, x == p, x == q)
    check(f'{what} is both {a} and {b}', 'unsat', x == a, x == b)
    control(f'{what} stated as {a} both times', 'sat', x == a, x == a)
