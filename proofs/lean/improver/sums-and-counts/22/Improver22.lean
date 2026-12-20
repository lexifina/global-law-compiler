-- proof-id: pf-4274d6a426ff
/-!
IMPROVER #22. Istria County, Službene novine 25/2026 item 74 (Pravilnik, Upravni odjel za održivi
razvoj), art 11: "18 radnih mjesta sa 26 izvršitelja, kako slijedi" vs the table that follows and the
art 12 descriptions. Rows read from the official PDF (pdftotext -layout), incl. rows 2.6 and 3.3 printed
without the trailing dot.
-/
namespace Improver22
/-- (row label, Broj izvršitelja), art 11 table. -/
def rows : List (String × Nat) :=
  [("1.1",1),("1.2",1),("1.3",1),("1.4",1),("1.5",1),("1.6",1),
   ("2.1",1),("2.2",1),("2.3",1),("2.4",2),("2.5",2),("2.6",1),("2.7",2),("2.8",1),("2.9",1),
   ("3.1",1),("3.2",2),("3.3",4),("3.4",1),("3.5",1)]
def total := (rows.map Prod.snd).sum
/-- art 12 'Opisi radnih mjesta': numbered descriptions per unit (department 6, sections 9 and 5). -/
def descriptions : List Nat := [6, 9, 5]
theorem table : rows.length = 20 ∧ total = 27 := by decide
theorem descriptions_agree : descriptions.sum = rows.length := by decide
/-- Both figures of the sentence disagree with the table; neither unit total is consistent with it. -/
theorem sentence_stale : rows.length ≠ 18 ∧ total ≠ 26 := by decide
/-- Minimal pairs: dropping any one row of 1 gives 26 executors but 19 posts; no subset of
exactly 18 rows sums to 26 unless two 1-rows go and a 1 is added elsewhere: the posts and executors
figures cannot both be met by deleting rows of the table. -/
theorem drop_one (i : Fin 20) (h : (rows.get i).2 = 1) :
    (rows.eraseIdx i).length = 19 ∧ ((rows.eraseIdx i).map Prod.snd).sum = 26 := by
  revert h; revert i; decide
theorem drop_two_ones_gives_25 : ∀ i j : Fin 20, i < j → (rows.get i).2 = 1 → (rows.get j).2 = 1 →
    (((rows.eraseIdx j).eraseIdx i).map Prod.snd).sum = 25 := by decide
end Improver22
#print axioms Improver22.drop_one
#print axioms Improver22.drop_two_ones_gives_25
