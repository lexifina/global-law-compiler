"""Malta, S.L. 9.22, regulation 13(2): the five things the Minister must verify about an authorised server.
Shared by rdz3d-4, rdz3d-4r and rdz3d-4r2, which differ in how far the word "not" reaches in items (b) and (d).

Text: "(a) has not been convicted ... of any crime of wilful homicide or of grievous bodily harm or any crime against
property aggravated ... by violence or ... any other serious crime; or (b) has not been declared bankrupt or his financial
position is precarious or otherwise ...; or (c) has not been discharged from the Police ...; or (d) is not a public officer
other than ..., or a member of the Police, or armed forces, or the prison services; or (e) has been convicted in Malta or
elsewhere of a crime against the person or against property and the application is made within five years from the
commission of the crime."
Encoded: each item with its own "not"; a recent conviction for a property crime with violence falls under (a) and under (e).
Assumed: nothing about which reading Parliament meant; the Maltese text prevails and was not compared here.
"""
import z3
from claim import always, check, control, done
from lists import every, some, without, turned, list_laws

B = z3.Bools('homicide_or_harm property_aggravated other_serious bankrupt precarious unsuitable discharged officer police forces prison '
             'recent b_narrow d_narrow recent_property_violence')
hom, prop, serious, bank, prec, unfit, disch, officer, police, forces, prison, recent, bn, dn, violent = B
LINKS = [z3.Implies(violent, prop), z3.Implies(violent, recent)]


def items(b_free, d_free):
    member = z3.Or(police, forces, prison)
    money = z3.If(bn, z3.And(bank, z3.Not(prec), z3.Not(unfit)), z3.Or(bank, prec, unfit)) if b_free else bank
    post = z3.If(dn, z3.And(officer, z3.Not(member)), z3.Or(officer, member)) if d_free else officer
    return dict(a=z3.Not(z3.Or(hom, prop, serious)), b=z3.Not(money), c=z3.Not(disch), d=z3.Not(post), e=recent)


def run(b_free=False, d_free=False):
    L = items(b_free, d_free); list_laws()
    never = [z3.Not(v) for v in (hom, prop, serious, recent, violent)]
    check('"or": a person convicted of a recent violent property crime fails the list', 'unsat', LINKS, violent, z3.Not(some(L)))
    check('and yet that person fails item (a)', 'unsat', LINKS, violent, L['a'])
    for x in ([True, False] if b_free else [None]):
        for y in ([True, False] if d_free else [None]):
            scope = ([bn == x] if x is not None else []) + ([dn == y] if y is not None else [])
            check(f'"or": item (e) alone lets such a person through (scopes {x}, {y})', 'sat', LINKS, scope, violent, z3.Not(some(without(L, 'e'))))
    check('"and": the list is met only with a recent conviction', 'unsat', LINKS, every(L), z3.Not(recent))
    check('"and": a person never convicted fails', 'unsat', LINKS, never, every(L))
    check('"and": somebody meets the list', 'sat', LINKS, every(L))
    check('"or": a person never convicted passes', 'unsat', LINKS, never, z3.Not(some(L)))
    fixed = turned(L, 'e')
    control('"not" added to (e): the convicted person can fail', 'sat', LINKS, violent, z3.Not(some(fixed)))
    control('"not" added to (e): the "and" list is met without a recent conviction', 'sat', LINKS, every(fixed), z3.Not(recent))
    control('(e) deleted: the convicted person can fail', 'sat', LINKS, violent, z3.Not(some(without(L, 'e'))))
    control('a recent crime that is not a crime against person or property: the person can fail', 'sat', LINKS[:1], violent, z3.Not(some(L)))
    done()
