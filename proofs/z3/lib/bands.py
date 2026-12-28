"""Ranges printed as "from A to B": a range printed the wrong way round is empty, and two rows of a table can overlap."""
import z3
from claim import always, check, control, done


def reversed_range(low, high, unit, mended):
    """"from low to high" with low > high. mended is a lower figure with which somebody could comply."""
    a, b, x = z3.Reals('a b x'); L, H = z3.RealVal(low), z3.RealVal(high)
    always('for all ends a and b, "from a to b" holds some value exactly when a <= b', z3.Exists([x], z3.And(x >= a, x <= b)) == (a <= b))
    check(f'no value lies from {low} to {high} {unit}', 'unsat', x >= L, x <= H)
    always('read the other way round it is not empty, so the order of the figures decides', z3.And(H <= L, z3.Exists([x], z3.And(x >= H, x <= L))))
    check(f'the lower limit alone can be met', 'sat', x >= L)
    check(f'the upper limit alone can be met', 'sat', x >= 0, x <= H)
    control(f'from {mended} to {high} {unit}', 'sat', x >= z3.RealVal(mended), x <= H)
    done()


