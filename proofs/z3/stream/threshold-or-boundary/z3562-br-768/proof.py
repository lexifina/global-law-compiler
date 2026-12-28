# proof-id: pf-cd8fe135f29d
"""Brazil, decree-law 768/1969, article 8, paragraph 2(b): one fee stated as two rates.
Text: "taxa de administração do contrato, no valor de 20% (dois por cento) sôbre as cotas de amortização e juros".
Encoded: base is the monthly instalment, fee the charge, both real numbers; the figure and the words each fix the fee.
Assumed: figure and words state one rate, and neither is said to prevail; the held text was checked, a printing error in the gazette was not excluded.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

base, fee, p, q = Reals('base fee p q'); rate = lambda r: fee == r * base
always('for any two rates, one fee fits both on a positive base only if the rates are equal', p == q, base > 0, rate(p), rate(q))
figure, words = rate(Q(20, 100)), rate(Q(2, 100))
check('20% and two per cent: no fee', 'unsat', base > 0, figure, words)
always('the figure asks ten times the words', p == 10 * q, base > 0, p == Q(20, 100) * base, q == Q(2, 100) * base)
control('the figure alone: 20 on a base of 100', 'unsat', base == 100, figure, fee != 20)
control('the words alone: 2 on a base of 100', 'unsat', base == 100, words, fee != 2)
control('no instalment due: a fee of zero fits both', 'sat', base == 0, figure, words)
control('"2%" printed: the fee exists', 'sat', base > 0, rate(Q(2, 100)), words)
done()
