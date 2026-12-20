import Poll
namespace Runoff.Poll
open Rank Name Outcome
abbrev Card := Rank × Rank
abbrev Box := List Card

def valid (l : Box) := l.all (fun p => raised p.1 p.2)
def early (l : Box) := l.map Prod.fst
def late (l : Box) := l.map Prod.snd
def reduce (l : Box) : Plans :=
  ⟨l.count (abc,abc), l.count (acb,acb), l.count (bac,abc), l.count (bac,bac),
   l.count (bca,abc), l.count (bca,bac), l.count (bca,bca), l.count (cab,acb),
   l.count (cab,cab), l.count (cba,acb), l.count (cba,cab), l.count (cba,cba)⟩

theorem profile (l : Box) (h : valid l) :
    (reduce l).prior = bins (early l) ∧ (reduce l).later = bins (late l) := by
  induction l with
  | nil => exact ⟨rfl,rfl⟩
  | cons k l ih =>
    simp only [valid,List.all_cons,Bool.and_eq_true] at h
    specialize ih h.2
    have hp := h.1
    rcases k with ⟨x,y⟩
    simp only [reduce,Plans.prior,Plans.later,bins,early,late,Profile.mk.injEq] at ih ⊢
    cases x <;> cases y <;> try contradiction
    all_goals simp (config := {decide := true}) <;> omega

def count (l : Box) :=
  valid l && decide (l.length ≥ 2) && decide (tally (early l) none A < tally (late l) none A) &&
    decide (poll (early l) = win) && decide (poll (late l) = loss)

theorem size (l : Box) (h : valid l) : (reduce l).prior.n = l.length := by
  rw [(profile l h).1, (tallies _).2.2.2.2.2, early,List.length_map]

theorem test (l : Box) : count l ↔ valid l ∧ (reduce l).switches := by
  simp only [count,Bool.and_eq_true,decide_eq_true_eq]
  by_cases h : valid l = true
  · have hu := bridge (early l)
    have hv := bridge (late l)
    rw [(tallies _).1,(tallies _).1,hu.1,hv.2,← (profile l h).1,← (profile l h).2]
    have q : (reduce l).switches → l.length ≥ 2 := by
      intro hsw
      have := minimum.2 l.length ⟨reduce l, size l h,hsw⟩
      omega
    unfold Plans.switches at q
    simp only [h, true_and, Plans.switches]
    grind
  · simp [h]

def deal (p : Plans) : Box :=
  List.replicate p.abc (abc,abc) ++ List.replicate p.acb (acb,acb) ++
  List.replicate p.bac_abc (bac,abc) ++ List.replicate p.bac (bac,bac) ++
  List.replicate p.bca_abc (bca,abc) ++ List.replicate p.bca_bac (bca,bac) ++
  List.replicate p.bca (bca,bca) ++ List.replicate p.cab_acb (cab,acb) ++
  List.replicate p.cab (cab,cab) ++ List.replicate p.cba_acb (cba,acb) ++
  List.replicate p.cba_cab (cba,cab) ++ List.replicate p.cba (cba,cba)

theorem unfold_box (p : Plans) : valid (deal p) ∧ reduce (deal p) = p := by
  constructor
  · simp only [valid, deal, List.all_append, Bool.and_eq_true, List.all_eq_true]
    simp [List.mem_replicate]; repeat' constructor
    all_goals intro; rfl
  · simp only [reduce,deal,List.count_append,List.count_replicate]
    simp (config := {decide := true})

theorem exact_size (n : Nat) : (∃ l : Box, l.length = n ∧ count l) ↔ possible n := by
  simp only [test]
  constructor
  · rintro ⟨l, rfl, h, hs⟩
    exact ⟨reduce l, size _ h, hs⟩
  · rintro ⟨p, rfl, hs⟩
    obtain ⟨a,b⟩ := unfold_box p
    have v := size _ a
    rw [b] at v
    exact ⟨deal p,v.symm,a,b.symm ▸ hs⟩

#print axioms exact_size
end Runoff.Poll
