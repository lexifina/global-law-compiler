# proof-id: pf-745041a1ab2b
"""Türkiye, regulation 23069, article 12: which single figure would have to change (extends z3s-z3066-190710).
Text: "öğretim elemanlarından beş ve ... temsil edecek iki kişi olmak üzere toplam dokuz kişiden oluşur" (five staff, two representatives, nine in all).
Encoded: any numbers; with the director in the chair as a possible extra member (0 or 1) and people holding several roles or not.
Assumed: "iki kişi" is two people in all; if two were meant for each of the two kinds of body, public and private, the nine would add up.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from boards import always, check, control, done, sizes

s, r, c, t = Ints('staff representatives chair total'); some = [s >= 0, r >= 0, c >= 0, c <= 1]
low, high = sizes([5, 2, 1])
always('nobody with two roles: the total is seven or eight', And(t >= 7, t <= 8), some, s == 5, r == 2, t == s + r + c)
always('people with several roles: five to eight', And(t >= 5, t <= 8), t >= low, t <= high)
always('the staff figure repairs it exactly at six or seven', Exists([c], And(c >= 0, c <= 1, s + 2 + c == 9)) == And(s >= 6, s <= 7), s >= 0)
always('the representatives figure exactly at three or four', Exists([c], And(c >= 0, c <= 1, 5 + r + c == 9)) == And(r >= 3, r <= 4), r >= 0)
check('two for each kind of body: nine without the director', 'sat', s == 5, r == 2 * 2, c == 0, s + r + c == 9)
control('the printed figures never give nine', 'unsat', some, s == 5, r == 2, s + r + c == 9)
done()
