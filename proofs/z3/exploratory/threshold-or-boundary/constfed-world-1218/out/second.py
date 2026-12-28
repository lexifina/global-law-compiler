# proof-id: pf-e63c8a80e1ac
"""Eight constitutional clauses of India, Canada and Argentina against the rule a court applied: where exactly do the two answers part?
Text and courts: India article 368(4) (no amendment "shall be called in question in any court on any ground") and the judgment on the 99th Amendment; article
323A(2)(d) and L. Chandra Kumar; article 124(2) and 124A; article 31B and I.R. Coelho; Canada Constitution Act 1982 section 52(1) ("of no force or effect")
and 2020 SCC 38; Argentina article 99(4) (new appointment at 75) and Fallos 322:1616, reversed by 340:257.
Encoded: the answer of the words and the answer of the court's rule over the facts either uses; dates as numbers year*10000 + month*100 + day.
Assumed: the words are read as a complete answer. A difference shows what the court's rule adds, not that the court was wrong.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

def part(name, words, court, where, near, *domain):
    check(f'{name}: the answers can differ', 'sat', domain, words != court)
    always(f'{name}: they differ exactly in one kind of case', (words != court) == where, domain)
    control(f'{name}: with one fact changed they agree', 'unsat', domain, near, words != court)

amendment, core = Bools('purported_amendment destroys_basic_structure')
part('India 368(4), may a court examine an amendment', Not(amendment), Or(Not(amendment), core), And(amendment, core), And(amendment, Not(core)))
bar = Function('barred', IntSort(), BoolSort()); a, t = Ints('appointments tribunals')
check('India 368(4): if every amendment is barred, no ruling on one is possible', 'unsat', ForAll([a], bar(a)), Not(bar(t)))
control('India 368(4): without the clause two rulings are', 'sat', Not(bar(a)), Not(bar(t)), a != t)

SC136, HC, SC32, LABOUR, OTHER = range(5); f = Int('forum'); forum = [f >= 0, f <= 4]
words, act, ruling = f == SC136, Or(f == SC136, f == LABOUR, f == SC32), lambda open_: Or(open_, f == HC, f == SC32)
part('India 323A(2)(d), which court may hear a service dispute', words, ruling(words), Or(f == HC, f == SC32), f == SC136, *forum)
part('India, section 28 of the Tribunals Act 1985', act, ruling(act), f == HC, f == LABOUR, *forum)

commission, collegium = Bools('commission_recommends collegium_recommends')
part('India 124(2), whose recommendation is needed', commission, collegium, Xor(commission, collegium), And(commission, collegium))
day = Int('day_listed'); listed, violates, structural, upheld = Bools('listed violates_rights damages_core upheld_before')
CUT = 19730424
part('India 31B, is a listed law immune', listed, And(listed, Not(And(day >= CUT, violates, structural, Not(upheld)))), And(listed, day >= CUT, violates, structural, Not(upheld)), And(listed, day == CUT - 1), Implies(structural, violates))

in_class, breach, running, personal = Bools('in_class breach suspension_running personal_relief')
now = Not(Or(personal, And(in_class, breach))); later = Not(Or(personal, And(in_class, breach, Not(running))))
part('Canada 52(1), does the duty to report bind during a suspended declaration', now, later, And(in_class, breach, running, Not(personal)), And(in_class, breach, Not(running)))
always('Canada: the suspension only adds duties', Implies(now, later))

age = Int('age'); renewed, in_mandate, delay_over = Bools('reappointed_with_consent convention_had_power five_years_over')
part('Argentina 99(4), may a judge stay at 75 without a new appointment', Not(And(age >= 75, delay_over, Not(renewed))), Not(And(in_mandate, age >= 75, delay_over, Not(renewed))),
     And(Not(in_mandate), age >= 75, delay_over, Not(renewed)), And(age == 74, Not(in_mandate)), age >= 0)
done()
