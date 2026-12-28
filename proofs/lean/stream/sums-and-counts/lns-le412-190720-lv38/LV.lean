-- proof-id: pf-d9f49794e0e5
import Poll
import WllLemmas.NoRecipient
namespace LV
-- §38(1) “Deputātu vietu sadalē nepiedalās ... mazāk par pieciem procentiem”
-- National test even for district awards. §38(2) “starp pārējiem ... kandidātu sarakstiem”,
-- “1, 3, 5, 7 ...”, “secīgi saņem tie kandidātu saraksti, kuriem atbilst lielākie dalījumi”.
-- Necessary projection of every award, NOT sufficiency. Even permit arbitrary quotient order,
-- ties and candidate ordering (§39); no sequence passes, so no refinement can pass.
def admitted (f : Facts) (p : Party) : Prop := 5*valid f ≤ 100*support f p
-- §8 “ievēlējamo deputātu skaitu”; §38 “ievēlētos deputātus nosaka”,
-- “kārtas numurs ir vienāds ar vēlēšanu apgabalā ievēlējamo deputātu skaitu”.
-- §§41–42 “Ja ievēlētais ... zaudējis vai nolicis savu mandātu” not initial seats.
def distribution (f : Facts) (result : District → List Party) : Prop :=
  ∀ d, (result d).length = quota f ∧ ∀ p ∈ result d, admitted f p
-- NoRecipient applied to the Riga projection of an arbitrary nationwide distribution.
theorem obstruction (f : Facts) (lawful : base f = true) (b : Nat)
    (cap : ∀ p, support f p ≤ b) (short : 100*b < 5*valid f)
    (result : District → List Party) : ¬distribution f result := by
  intro h
  have reg : regular f = true := by
    simp only [base, Bool.and_eq_true] at lawful
    exact lawful.1.1.1.1.1.1.1.1.1
  have total : 5*quota f=100 := by
    simp only [regular, Bool.and_eq_true, decide_eq_true_eq] at reg
    exact reg.2.2.2.2.2.2.2.2.2.2
  obtain ⟨size, restrict⟩ := h 0
  apply WllLemmas.NoRecipient.impossible (support f) (valid f) 100 5 b cap short (result 0)
  · omega
  · exact restrict
theorem conflict : base example26 = true ∧ ∀ result, ¬distribution example26 result := by
  refine ⟨reachable.1, fun result => obstruction example26 reachable.1 5100 ?_ ?_ result⟩
  · intro p
    change 5*(1000+p.val) ≤ 5100
    omega
  · rw [reachable.2.1]; decide
-- §38(2)(2–4) control without exclusion. First 20 distinct names in descending
-- support, each receives one seat. Even the omitted first quotient beats all seconds.
def firsts : List Party := (List.finRange 21).reverse.take 20
theorem ungated : firsts.length = quota example26 ∧ firsts.Nodup ∧
    (∀ p : Party, p ∈ firsts ↔ 0 < p.val) ∧
    (∀ p q : Party, p.val < q.val → example26.votes p < example26.votes q) ∧
    (∀ p q : Party, example26.votes p < 3*example26.votes q) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_, ?_⟩
  · intro p q h; change 1000+p.val < 1000+q.val; omega
  · intro p q; change 1000+p.val < 3*(1000+q.val); omega
-- §§22,32–33. All actual voters in a block (Fin size) cast precisely one ballot.
-- Count by list within each block. A paper for q cannot come from another block.
theorem blockCount (f : Facts) (p q : Party) :
    ((List.finRange (f.votes p)).filter (fun i => casting f p i.val == some q)).length =
    (if p=q then f.votes p else 0) := by
  have eq : (fun i : Fin (f.votes p) => casting f p i.val == some q) =
      (fun _ => decide (p=q)) := by
    funext i; simp [casting, i.isLt]; by_cases h : p=q <;> simp [h]
  rw [eq]; by_cases h : p=q
  · subst q; simp [List.filter_eq_self.mpr]
  · simp [h]
/-- Exact, any facts with a seat to give: a distribution exists iff some list reaches five per cent nationally. -/
theorem distribution_iff (f : Facts) (seats : 0 < quota f) : (∃ r, distribution f r) ↔ ∃ p, admitted f p := by
  constructor
  · rintro ⟨r, h⟩
    obtain ⟨len, all⟩ := h 0
    match e : r 0, len, all with
    | [], len, _ => simp at len; omega
    | p :: _, _, all => exact ⟨p, all p (by simp)⟩
  · rintro ⟨p, hp⟩
    exact ⟨fun _ => List.replicate (quota f) p, fun _ => ⟨by simp, fun q hq => by rw [List.eq_of_mem_replicate hq]; exact hp⟩⟩
end LV
#print axioms LV.blockCount
#print axioms LV.ungated
#print axioms LV.unique
#print axioms LV.contributes
#print axioms LV.reachable
#print axioms LV.obstruction
#print axioms LV.conflict
#print axioms LV.distribution_iff
