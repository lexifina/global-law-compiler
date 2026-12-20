import Quota
import Scatter
open Roster Roster.Row Trade

def showOne (xs : Table) : List Nat :=
  let out : Pick → List Nat := fun f => [voice (xs.filter f), total (xs.filter f), (accept xs f).toNat]
  [xs.length, voice xs, total xs, (test xs).toNat] ++ out p ++ out q ++ out r ++ out t ++
  xs.flatMap fun x => [x.shares,x.p.toNat,x.q.toNat,x.r.toNat,x.t.toNat]

def Result (xs : Table) := Sharp xs.length (total xs) ∧
  ∀ ws threshold, ¬ ∀ f : Pick, accept xs f ↔ threshold ≤ score ws f xs

theorem useTest (xs : Table) (h : test xs) : Result xs := ⟨Roster.floor h, impossible h⟩
#print axioms useTest
def xs1 := expand {n:=1,s:=617} {n:=1,s:=619} {n:=614,s:=616} {n:=614,s:=614} {n:=628,s:=628} {n:=1,s:=287}
theorem win1 : Result xs1 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=1,s:=617} {n:=1,s:=619} {n:=614,s:=616} {n:=614,s:=614} {n:=628,s:=628} {n:=1,s:=287})
def xs2 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=64} {n:=1,s:=64} {n:=5,s:=288} {n:=1,s:=111}
theorem win2 : Result xs2 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=64} {n:=1,s:=64} {n:=5,s:=288} {n:=1,s:=111})
def xs3 := expand {n:=2,s:=48} {n:=2,s:=2} {n:=1,s:=158} {n:=1,s:=216} {n:=2,s:=407} {n:=0,s:=0}
theorem win3 : Result xs3 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=48} {n:=2,s:=2} {n:=1,s:=158} {n:=1,s:=216} {n:=2,s:=407} {n:=0,s:=0})
def xs4 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=132} {n:=1,s:=50} {n:=3,s:=216} {n:=0,s:=0}
theorem win4 : Result xs4 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=132} {n:=1,s:=50} {n:=3,s:=216} {n:=0,s:=0})
def xs5 := expand {n:=4,s:=4} {n:=4,s:=4} {n:=1,s:=7} {n:=1,s:=7} {n:=13,s:=273} {n:=1,s:=219}
theorem win5 : Result xs5 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=4,s:=4} {n:=4,s:=4} {n:=1,s:=7} {n:=1,s:=7} {n:=13,s:=273} {n:=1,s:=219})
def xs6 := expand {n:=1,s:=12} {n:=1,s:=334} {n:=1,s:=126} {n:=2,s:=3} {n:=1,s:=295} {n:=1,s:=1}
theorem fail6 : ¬ test xs6 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=12} {n:=1,s:=334} {n:=1,s:=126} {n:=2,s:=3} {n:=1,s:=295} {n:=1,s:=1})
def xs7 := expand {n:=2,s:=38} {n:=1,s:=2} {n:=1,s:=1} {n:=1,s:=211} {n:=2,s:=219} {n:=0,s:=0}
theorem fail7 : ¬ test xs7 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=2,s:=38} {n:=1,s:=2} {n:=1,s:=1} {n:=1,s:=211} {n:=2,s:=219} {n:=0,s:=0})
def xs8 := expand {n:=1,s:=348} {n:=1,s:=13} {n:=2,s:=2} {n:=1,s:=2} {n:=1,s:=414} {n:=1,s:=1}
theorem fail8 : ¬ test xs8 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=348} {n:=1,s:=13} {n:=2,s:=2} {n:=1,s:=2} {n:=1,s:=414} {n:=1,s:=1})
def xs9 := expand {n:=1,s:=9} {n:=2,s:=31} {n:=1,s:=207} {n:=1,s:=5} {n:=2,s:=219} {n:=0,s:=0}
theorem fail9 : ¬ test xs9 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=9} {n:=2,s:=31} {n:=1,s:=207} {n:=1,s:=5} {n:=2,s:=219} {n:=0,s:=0})
def xs10 := expand {n:=1,s:=257} {n:=1,s:=251} {n:=1,s:=1} {n:=1,s:=1} {n:=2,s:=620} {n:=1,s:=1}
theorem fail10 : ¬ test xs10 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=257} {n:=1,s:=251} {n:=1,s:=1} {n:=1,s:=1} {n:=2,s:=620} {n:=1,s:=1})
def xs11 := expand {n:=1,s:=7} {n:=1,s:=1} {n:=1,s:=251} {n:=1,s:=257} {n:=2,s:=614} {n:=1,s:=1}
theorem fail11 : ¬ test xs11 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=7} {n:=1,s:=1} {n:=1,s:=251} {n:=1,s:=257} {n:=2,s:=614} {n:=1,s:=1})
def xs12 := expand {n:=2,s:=14} {n:=2,s:=20} {n:=1,s:=196} {n:=1,s:=189} {n:=2,s:=390} {n:=0,s:=0}
theorem win12 : Result xs12 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=14} {n:=2,s:=20} {n:=1,s:=196} {n:=1,s:=189} {n:=2,s:=390} {n:=0,s:=0})
def xs13 := expand {n:=1,s:=7} {n:=1,s:=7} {n:=4,s:=4} {n:=4,s:=4} {n:=13,s:=282} {n:=1,s:=226}
theorem win13 : Result xs13 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=1,s:=7} {n:=1,s:=7} {n:=4,s:=4} {n:=4,s:=4} {n:=13,s:=282} {n:=1,s:=226})
def xs14 := expand {n:=4,s:=19} {n:=4,s:=4} {n:=1,s:=7} {n:=1,s:=22} {n:=12,s:=12} {n:=1,s:=2}
theorem win14 : Result xs14 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=4,s:=19} {n:=4,s:=4} {n:=1,s:=7} {n:=1,s:=22} {n:=12,s:=12} {n:=1,s:=2})
def xs15 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=3} {n:=1,s:=4} {n:=4,s:=4} {n:=0,s:=0}
theorem win15 : Result xs15 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=3} {n:=1,s:=4} {n:=4,s:=4} {n:=0,s:=0})
def xs16 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=5} {n:=1,s:=3} {n:=4,s:=4} {n:=0,s:=0}
theorem win16 : Result xs16 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=5} {n:=1,s:=3} {n:=4,s:=4} {n:=0,s:=0})
def xs17 := expand {n:=4,s:=4} {n:=4,s:=4} {n:=1,s:=7} {n:=1,s:=7} {n:=134,s:=134} {n:=62,s:=105}
theorem win17 : Result xs17 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=4,s:=4} {n:=4,s:=4} {n:=1,s:=7} {n:=1,s:=7} {n:=134,s:=134} {n:=62,s:=105})
def xs18 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=11} {n:=1,s:=3} {n:=7,s:=13} {n:=1,s:=1}
theorem win18 : Result xs18 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=11} {n:=1,s:=3} {n:=7,s:=13} {n:=1,s:=1})
def xs19 := expand {n:=1,s:=3} {n:=2,s:=2} {n:=1,s:=1} {n:=2,s:=2} {n:=4,s:=4} {n:=1,s:=2}
theorem fail19 : ¬ test xs19 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=3} {n:=2,s:=2} {n:=1,s:=1} {n:=2,s:=2} {n:=4,s:=4} {n:=1,s:=2})
def xs20 := expand {n:=0,s:=0} {n:=1,s:=6} {n:=2,s:=2} {n:=1,s:=1} {n:=3,s:=4} {n:=0,s:=0}
theorem fail20 : ¬ test xs20 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=0,s:=0} {n:=1,s:=6} {n:=2,s:=2} {n:=1,s:=1} {n:=3,s:=4} {n:=0,s:=0})
def xs21 := expand {n:=2,s:=3} {n:=1,s:=3} {n:=2,s:=2} {n:=1,s:=1} {n:=3,s:=4} {n:=1,s:=1}
theorem fail21 : ¬ test xs21 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=2,s:=3} {n:=1,s:=3} {n:=2,s:=2} {n:=1,s:=1} {n:=3,s:=4} {n:=1,s:=1})
def xs22 := expand {n:=1,s:=1} {n:=2,s:=2} {n:=1,s:=7} {n:=0,s:=0} {n:=4,s:=4} {n:=0,s:=0}
theorem fail22 : ¬ test xs22 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=1} {n:=2,s:=2} {n:=1,s:=7} {n:=0,s:=0} {n:=4,s:=4} {n:=0,s:=0})
def xs23 := expand {n:=2,s:=2} {n:=1,s:=3} {n:=1,s:=1} {n:=1,s:=1} {n:=6,s:=6} {n:=1,s:=1}
theorem fail23 : ¬ test xs23 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=2,s:=2} {n:=1,s:=3} {n:=1,s:=1} {n:=1,s:=1} {n:=6,s:=6} {n:=1,s:=1})
def xs24 := expand {n:=1,s:=1} {n:=1,s:=1} {n:=2,s:=2} {n:=1,s:=2} {n:=6,s:=6} {n:=1,s:=1}
theorem fail24 : ¬ test xs24 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=1} {n:=1,s:=1} {n:=2,s:=2} {n:=1,s:=2} {n:=6,s:=6} {n:=1,s:=1})
def xs25 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=4} {n:=1,s:=3} {n:=4,s:=4} {n:=0,s:=0}
theorem win25 : Result xs25 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=4} {n:=1,s:=3} {n:=4,s:=4} {n:=0,s:=0})
#eval showOne (expand {n:=2,s:=14} {n:=2,s:=20} {n:=1,s:=196} {n:=1,s:=189} {n:=2,s:=390} {n:=0,s:=0})
def xs26 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=127} {n:=1,s:=127} {n:=2,s:=306} {n:=0,s:=0}
theorem win26 : Result xs26 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=127} {n:=1,s:=127} {n:=2,s:=306} {n:=0,s:=0})
def xs27 := expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=133} {n:=1,s:=141} {n:=2,s:=329} {n:=0,s:=0}
theorem win27 : Result xs27 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=133} {n:=1,s:=141} {n:=2,s:=329} {n:=0,s:=0})
def xs28 := expand {n:=1,s:=19} {n:=1,s:=105} {n:=1,s:=1} {n:=2,s:=2} {n:=2,s:=112} {n:=1,s:=1}
theorem fail28 : ¬ test xs28 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=19} {n:=1,s:=105} {n:=1,s:=1} {n:=2,s:=2} {n:=2,s:=112} {n:=1,s:=1})
def xs29 := expand {n:=2,s:=3} {n:=1,s:=96} {n:=1,s:=1} {n:=1,s:=85} {n:=3,s:=4} {n:=0,s:=0}
theorem fail29 : ¬ test xs29 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=2,s:=3} {n:=1,s:=96} {n:=1,s:=1} {n:=1,s:=85} {n:=3,s:=4} {n:=0,s:=0})
def xs30 := expand {n:=1,s:=105} {n:=1,s:=19} {n:=2,s:=2} {n:=1,s:=1} {n:=2,s:=112} {n:=1,s:=1}
theorem fail30 : ¬ test xs30 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=105} {n:=1,s:=19} {n:=2,s:=2} {n:=1,s:=1} {n:=2,s:=112} {n:=1,s:=1})
def xs31 := expand {n:=1,s:=82} {n:=2,s:=2} {n:=1,s:=98} {n:=1,s:=1} {n:=3,s:=3} {n:=0,s:=0}
theorem fail31 : ¬ test xs31 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=82} {n:=2,s:=2} {n:=1,s:=98} {n:=1,s:=1} {n:=3,s:=3} {n:=0,s:=0})
def xs32 := expand {n:=1,s:=126} {n:=1,s:=126} {n:=1,s:=1} {n:=1,s:=1} {n:=3,s:=306} {n:=1,s:=1}
theorem fail32 : ¬ test xs32 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=126} {n:=1,s:=126} {n:=1,s:=1} {n:=1,s:=1} {n:=3,s:=306} {n:=1,s:=1})
def xs33 := expand {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=126} {n:=1,s:=126} {n:=3,s:=306} {n:=1,s:=1}
theorem fail33 : ¬ test xs33 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=126} {n:=1,s:=126} {n:=3,s:=306} {n:=1,s:=1})
def xs34 := expand {n:=1,s:=127} {n:=1,s:=127} {n:=2,s:=2} {n:=2,s:=2} {n:=2,s:=306} {n:=0,s:=0}
theorem win34 : Result xs34 := useTest _ ((complete _ _ _ _ _ _).mpr (by decide))
#eval showOne (expand {n:=1,s:=127} {n:=1,s:=127} {n:=2,s:=2} {n:=2,s:=2} {n:=2,s:=306} {n:=0,s:=0})
def xs35 := expand {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1}
theorem fail35 : ¬ test xs35 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1} {n:=1,s:=1})
def xs36 := expand {n:=2,s:=2} {n:=1,s:=3} {n:=2,s:=2} {n:=1,s:=3} {n:=12,s:=1942} {n:=1,s:=1588}
theorem fail36 : ¬ test xs36 := mt (complete _ _ _ _ _ _).mp (by decide)
#eval showOne (expand {n:=2,s:=2} {n:=1,s:=3} {n:=2,s:=2} {n:=1,s:=3} {n:=12,s:=1942} {n:=1,s:=1588})
