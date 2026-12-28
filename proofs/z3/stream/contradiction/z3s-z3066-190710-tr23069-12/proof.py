# proof-id: pf-2638f735901f
"""Türkiye, regulation no. 23069 on a research centre of Hatay Mustafa Kemal University, article 12: an advisory board of nine cannot be filled.
Text: "Üniversite öğretim elemanlarından beş ve kamu ve özel sektör kurum ve kuruluşlarını temsil edecek iki kişi
olmak üzere toplam dokuz kişiden oluşur": five of the teaching staff and two representatives, nine in all; it meets "Müdürün başkanlığında".
Encoded: people counted by the roles they hold (staff, representative, chair), so one person may hold several.
Assumed: every member holds one of the three roles, and there is one director.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

n = Ints('F R FR C FC RC FRC'); role = lambda b: Sum([v for i, v in enumerate(n, 1) if i & b])
people = [v >= 0 for v in n]; staff, reps, chairs, total = role(1), role(2), role(4), Sum(n)
f, r, c = Ints('f r c')
always('for all quotas, people with roles never outnumber the roles', total <= f + r + c, people, staff == f, reps == r, chairs == c)
quota = [staff == 5, reps == 2]
check('nine members with one director', 'unsat', people, quota, chairs <= 1, total == 9)
check('eight is possible', 'sat', people, quota, chairs == 1, total == 8)
always('the board has five to eight members, whatever roles overlap', And(total >= 5, total <= 8), people, quota, chairs <= 1)
check('nine needs a second person in the chair', 'unsat', people, quota, total == 9, chairs < 2)
control('six of the teaching staff', 'sat', people, staff == 6, reps == 2, chairs == 1, total == 9)
control('three representatives', 'sat', people, staff == 5, reps == 3, chairs == 1, total == 9)
control('a stated total of eight', 'sat', people, quota, chairs <= 1, total == 8)
done()
