-- proof-id: pf-edda86bc3427
import WllLemmas.BlockSlack
-- QBZ 1549, 19.11.2008. Quotas, not enrollment counts.
namespace Intake
structure Scope where
  startYear : Nat
  endYear : Nat
  publicSector : Bool
  cycle : Nat
  partTime : Bool
-- 1 “në institucionet publike të arsimit të lartë, për vitin akademik
-- 2008-2009, për studimet e ciklit të parë, me kohë të pjesshme”
def covered (s : Scope) := s.startYear = 2008 ∧ s.endYear = 2009 ∧
  s.publicSector = true ∧ s.cycle = 1 ∧ s.partTime = true
-- 15 “Ky vendim hyn në fuqi menjëherë”; 14 “që mbeten të parealizuara,
-- rishpërndahen ... nga Ministria” later redistribution is not initial setting.
inductive Stage where | beforeEffect | initial | residual
-- 8 “sipas kritereve të përcaktuara nga vetë institucionet” applies to
-- candidates, not the quota schedule. No applicant, award or fill assumption.
structure Plan where
  blocks : List (Nat × Nat)
  transfer : Nat
  foreignPlaces : Nat
def A (p : Plan) := (p.blocks.map Prod.fst).sum
def B (p : Plan) := (p.blocks.map Prod.snd).sum
-- 1 “të jenë 4 845. Këto kuota ndahen ... a) për programet e studimit të
-- ciklit të parë, me kohë të pjesshme 3 045; b) për programe të dyta studimi
-- 1 400; c) për transferim studimesh 200; ç) për shtetasit e huaj 200.”
def base (s : Scope) (t : Stage) (p : Plan) := covered s ∧ t = .initial ∧
  A p + B p + p.transfer + p.foreignPlaces = 4845 ∧
  A p = 3045 ∧ B p = 1400 ∧ p.transfer = 200 ∧ p.foreignPlaces = 200
-- 2 “sipas shkronjave ‘a’ e ‘b’ ... sipas programeve të studimit dhe
-- institucioneve publike ... Këto kuota ndahen në raportin 2:1, përkatësisht”
-- Permit even ceiling for a's share of each block, dropping any lower bound.
-- 3a ≤ 2(a+b)+2 is the integer ceiling bound. Exact split also satisfies it.
def ratio (p : Plan) := ∀ x ∈ p.blocks, 3*x.1 ≤ 2*(x.1+x.2)+2
-- No table arithmetic imposed. National split uses one block; as robustness
-- test also allow arbitrary blocks up to 96 (table “PROGRAMI I STUDIMIT”,
-- 96 interior rows including repeated header, only 66 positive cells).
theorem conflict (s : Scope) (t : Stage) (p : Plan) (h : base s t p)
    (size : p.blocks.length ≤ 96) : ¬ ratio p := by
  intro hr
  have bound : A p ≤ 2 * B p + 2 * p.blocks.length :=
    WllLemmas.blockSlack p.blocks Prod.fst Prod.snd 2 2 (by
      intro x hx
      have := hr x hx
      omega)
  obtain ⟨_,_,_,ha,hb,_,_⟩ := h
  omega
def year : Scope := ⟨2008,2009,true,1,true⟩
def national : Plan := ⟨[(3045,1400)],200,200⟩
theorem possible : base year .initial national := by
  unfold base covered A B year national
  simp
theorem witness : ¬ ratio national := conflict year .initial national possible (by decide)
#print axioms WllLemmas.blockSlack
#print axioms conflict
#print axioms possible
#print axioms witness
/-- Exact need: a schedule with these totals whose rows all keep the 2:1 ratio (rounded up) has at least 123 rows; the
table has 96 at most. -/
theorem rows_needed (s : Scope) (t : Stage) (p : Plan) (h : base s t p) (hr : ratio p) : 123 ≤ p.blocks.length :=
  Nat.le_of_not_lt fun few => by
    have bound : A p ≤ 2 * B p + 2 * p.blocks.length :=
      WllLemmas.blockSlack p.blocks Prod.fst Prod.snd 2 2 (by
        intro x hx
        have := hr x hx
        omega)
    obtain ⟨_,_,_,ha,hb,_,_⟩ := h
    omega
/-- Exact: a schedule with these totals and the ratio in every row exists with n rows iff n ≥ 123. The witness is the
extreme one: 122 rows of (2, 0), one of (2801, 1400), the rest empty. -/
theorem rows_iff (n : Nat) : (∃ p, base year .initial p ∧ ratio p ∧ p.blocks.length = n) ↔ 123 ≤ n := by
  constructor
  · rintro ⟨p, h, r, rfl⟩; exact rows_needed year .initial p h r
  · intro h
    refine ⟨⟨List.replicate 122 (2,0) ++ (2801,1400) :: List.replicate (n-123) (0,0),200,200⟩, ?_, ?_, ?_⟩
    · have z : ∀ k, (List.replicate k (0 : Nat)).sum = 0 := fun k => by
        induction k with
        | zero => rfl
        | succ k ih => rw [List.replicate_succ, List.sum_cons, ih]
      have two : ∀ k, (List.replicate k (2 : Nat)).sum = 2 * k := fun k => by
        induction k with
        | zero => rfl
        | succ k ih => rw [List.replicate_succ, List.sum_cons, ih]; omega
      have a := two 122
      simp only [base, covered, A, B, year, List.map_append, List.map_cons, List.map_replicate, List.sum_append,
        List.sum_cons, z, a]
      simp
    · intro x hx
      rcases List.mem_append.1 hx with q | q
      · rw [List.eq_of_mem_replicate q]; decide
      · rcases List.mem_cons.1 q with q | q
        · rw [q]; decide
        · rw [List.eq_of_mem_replicate q]; decide
    · simp only [List.length_append, List.length_cons, List.length_replicate]; omega
/-- Control: 4445 places split 2:1 (2963 and 1482) keep the ratio. -/
theorem split_control : ratio ⟨[(2963,1482)],200,200⟩ ∧ 2963 + 1482 = 3045 + 1400 := by
  unfold ratio; simp
end Intake
#print axioms Intake.rows_needed
#print axioms Intake.rows_iff
#print axioms Intake.split_control
