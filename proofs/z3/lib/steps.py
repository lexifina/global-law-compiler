"""Follow a rule over every value of one number, not only the first few.

steps(state, lo, hi) lists the maximal runs of whole numbers on which state(d) is the same.
It needs a state whose parts each move in one direction only as d grows: then equal ends mean equal everywhere between.
"""


def steps(state, lo, hi):
    """[(first, last, value), ...] covering lo..hi."""
    out = []; todo = [(lo, state(lo), hi, state(hi))]
    while todo:
        a, sa, b, sb = todo.pop()
        if sa == sb or b - a <= 1:
            for x, y, s in ([(a, b, sa)] if sa == sb else [(a, a, sa), (b, b, sb)]):
                if out and out[-1][2] == s: out[-1] = (out[-1][0], max(y, out[-1][1]), s)
                else: out.append((x, y, s))
            continue
        # look near the lower end first: most changes come early on a long range
        m = (a + b) // 2 if b < 4 * (a + 1) else 2 * a + 1
        sm = state(m); todo += [(m, sm, b, sb), (a, sa, m, sm)]
    return out
