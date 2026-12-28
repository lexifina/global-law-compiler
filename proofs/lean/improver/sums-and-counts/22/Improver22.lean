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
/-- Minimal pair: dropping any one row of 1 gives 26 executors but 19 posts. -/
theorem drop_one (i : Fin 20) (h : (rows.get i).2 = 1) :
    (rows.eraseIdx i).length = 19 ∧ ((rows.eraseIdx i).map Prod.snd).sum = 26 := by
  revert h; revert i; decide
theorem drop_two_ones_gives_25 : ∀ i j : Fin 20, i < j → (rows.get i).2 = 1 → (rows.get j).2 = 1 →
    (((rows.eraseIdx j).eraseIdx i).map Prod.snd).sum = 25 := by decide
/-- Every row has at least one executor, so leaving out rows loses at least one executor each. -/
theorem sublist_loss : ∀ {l r : List (String × Nat)}, l.Sublist r → (∀ e ∈ r, 1 ≤ e.2) →
    (l.map Prod.snd).sum + r.length ≤ (r.map Prod.snd).sum + l.length := by
  intro l r h
  induction h with
  | slnil => intro _; simp
  | cons a _ ih =>
    intro hr
    have h1 := ih fun e he => hr e (List.mem_cons_of_mem _ he)
    have h2 := hr a List.mem_cons_self
    simp only [List.map_cons, List.sum_cons, List.length_cons]; omega
  | cons_cons a _ ih =>
    intro hr
    have h1 := ih fun e he => hr e (List.mem_cons_of_mem _ he)
    simp only [List.map_cons, List.sum_cons, List.length_cons]; omega
/-- The two figures of the sentence cannot both be met by leaving out rows of the table, whichever rows go:
18 posts have at most 25 executors. -/
theorem no_eighteen_with_26 (l : List (String × Nat)) (h : l.Sublist rows) (hl : l.length = 18) :
    (l.map Prod.snd).sum ≤ 25 := by
  have h1 := sublist_loss h (by decide)
  have h2 : (rows.map Prod.snd).sum = 27 := table.2
  have h3 := table.1
  omega
/-- Control: 19 rows with 26 executors do occur. -/
theorem nineteen_with_26 : ∃ l : List (String × Nat), l.Sublist rows ∧ l.length = 19 ∧ (l.map Prod.snd).sum = 26 :=
  ⟨rows.tail, List.tail_sublist _, by decide, by decide⟩
end Improver22
#print axioms Improver22.drop_one
#print axioms Improver22.no_eighteen_with_26
#print axioms Improver22.nineteen_with_26
#print axioms Improver22.drop_two_ones_gives_25
