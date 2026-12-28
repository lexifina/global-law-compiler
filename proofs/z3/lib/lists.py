"""Lettered lists of conditions: what the joining word and the sense of one item do to the whole list.

The general rules are proved for lists of every length. A list of the law is then a dict {letter: condition}.
"""
import z3
from claim import always, check, control, done, equal, fail


def every(items): return z3.And(*items.values()) if items else z3.BoolVal(True)
def some(items): return z3.Or(*items.values()) if items else z3.BoolVal(False)
def without(items, *letters): return {k: v for k, v in items.items() if k not in letters}
def turned(items, *letters): return {k: z3.Not(v) if k in letters else v for k, v in items.items()}


def list_laws():
    """For every number n of items: 'and' is narrower than 'or', and they part exactly when two items differ;
    turning one item round gives a list that nobody can meet together with the original, and the two lists
    between them take in exactly the people who meet all the other items."""
    P = z3.Array('meets', z3.IntSort(), z3.BoolSort()); n, c, i, j = z3.Ints('n c i j')
    inside = lambda v: z3.And(v >= 0, v < n)
    each = lambda f: z3.ForAll([i], z3.Implies(inside(i), f(i)))
    one = lambda f: z3.Exists([i], z3.And(inside(i), f(i)))
    both, either = each(lambda v: P[v]), one(lambda v: P[v])
    always('every list: "and" implies "or"', z3.Implies(both, either), n >= 1)
    always('every list: "and" and "or" differ exactly when one item holds and another fails',
           (both != either) == z3.Exists([i, j], z3.And(inside(i), inside(j), P[i], z3.Not(P[j]))), n >= 1)
    rest = each(lambda v: z3.Or(v == c, P[v])); other = z3.And(rest, z3.Not(P[c]))
    always('every list: nobody meets it both as printed and with item c turned round', z3.Not(z3.And(both, other)), inside(c))
    always('every list: the two together take in exactly those who meet the other items', z3.Or(both, other) == rest, inside(c))


def turned_item(items, letters, domain=(), example=()):
    """The printed list (joined by 'and') against the same list with the named items turned round."""
    printed, meant = every(items), every(turned(items, *letters)); domain = list(domain)
    list_laws()
    check('someone meets the list as printed', 'sat', domain, printed)
    check('someone meets the list with ' + ', '.join(f'({k})' for k in letters) + ' turned round', 'sat', domain, meant)
    check('nobody meets both', 'unsat', domain, printed, meant)
    for k in letters:
        check(f'the printed list admits only people to whom ({k}) applies', 'unsat', domain, printed, z3.Not(items[k]))
        control(f'without ({k}) it admits others too', 'sat', domain, every(without(items, k)), z3.Not(items[k]))
    if example: check('the plain case meets the turned list and not the printed one', 'sat', domain, list(example), meant, z3.Not(printed))
    return printed, meant


def joined(items, domain=(), only=()):
    """The same items joined by 'and' and by 'or'; `only` lists items that can each be the only one to hold."""
    both, either = every(items), some(items); domain = list(domain)
    list_laws()
    check('all items can hold together', 'sat', domain, both)
    check('"and" is never wider than "or"', 'unsat', domain, both, z3.Not(either))
    for k in only or items:
        alone = [z3.Not(v) for l, v in items.items() if l != k]
        check(f'only ({k}) applies: "or" is met and "and" is not', 'sat', domain, items[k], alone, either, z3.Not(both))
    control('when every item gives the same answer the joining word does not matter', 'unsat', domain, z3.Or(every(items), every(turned(items, *items))), both != either)
    return both, either
