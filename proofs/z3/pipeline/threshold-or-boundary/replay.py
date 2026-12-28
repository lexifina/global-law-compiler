# proof-id: pf-5c5f923a594b
"""Eight places where a number is written twice (word and figure) or a date carries a weekday, each with one changed copy.
Text: held texts of Cameroon (Law 2024-008 article 170, "trois (05) mois": differs), Chad (constitution of 2018 articles 131, "quatre (14) mois": differs, and
158, "quarante-et-trois (43)"), Algeria (constitution article 186, twelve (12)), Coban (Guatemala, "treinta y seis (36)"), Senegal (Law 2023-15 article 62,
"quarante-cinq (45) jours"), Marshall Islands (rule 26.3, "November 1, 2023"), Congo (order 26582 of 2024, "jeudi 26 décembre 2024").
Encoded: number words by their value, tens and units added; dates in the Gregorian calendar of lib/inside_z3.py. Assumed: word and figure mean one number.
This is a check of eight readings with their controls; it says nothing about how many such places other laws hold.
The Chadian constitution of 29 December 2023 replaced that of 2018: article 136 now says "quatre mois" and article 168 "quarante-et-un membres" (1 + 20 + 20), so both
Chadian readings are of a former text.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done, number
from inside_z3 import NAMES, calendar_laws, valid, weekday

word, figure, tens, units = Ints('word figure tens units')
always('tens and units give each number from 20 to 99 in one way', And(tens == word / 10, units == word % 10), word == 10 * tens + units, units >= 0, units <= 9, tens >= 2, tens <= 9)
for place, value, printed in [('Cameroon, article 170', 3, 5), ('Chad, article 131', 4, 14), ('Chad, article 158', 40 + 3, 43), ('Algeria, article 186', 2 + 10, 12), ('Coban, article 7', 30 + 6, 36), ('Senegal, article 62', 40 + 5, 45)]:
    fits = value == printed
    check(f'{place}: word and figure {"agree" if fits else "disagree"}', 'sat' if fits else 'unsat', word == value, figure == printed, word == figure)
    if fits: control(f'{place}: the figure {printed + 1} would not agree', 'unsat', word == value, figure == printed + 1, word == figure)
    else: control(f'{place}: the figure {value} would agree', 'sat', word == value, figure == value, word == figure)
calendar_laws(); y, m, d = Ints('y m d')
on = lambda a, b, c: [y == a, m == b, d == c]
check('26 December 2024 is a Thursday, as printed', 'unsat', on(2024, 12, 26), weekday(y, m, d) != NAMES.index('Thursday'))
control('"vendredi" in its place would be wrong', 'unsat', on(2024, 12, 26), weekday(y, m, d) == NAMES.index('Friday'))
check('1 November 2023 exists', 'sat', on(2023, 11, 1), valid(y, m, d))
control('31 November 2023 does not', 'unsat', on(2023, 11, 31), valid(y, m, d))
always('and in no year does 31 November or 31 April', Not(And(*valid(y, m, d))), d == 31, Or(m == 4, m == 11))
check('20 February 2028 is a Sunday', 'unsat', on(2028, 2, 20), weekday(y, m, d) != NAMES.index('Sunday'))
done()
