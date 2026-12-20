import MatchD
namespace RuleSpan.Lex
open List
variable {h : Fact} {D : Book} {s : Text}

theorem small_append {u : Text} (le : h.stop ≤ s.length) :
    h.real D (s ++ u) ↔ h.real D s := by
  unfold Fact.stop at le
  rw [real_iff,real_iff,drop_append_of_le_length (by omega : h.atCp ≤ s.length),
    prefix_iff_eq_take,prefix_iff_eq_take,take_append_of_le_length (by rw [length_drop]; omega)]

theorem width_bound {e : Entry} (p : e ∈ D) : e.key.length ≤ width D := by
  induction D with
  | nil => simp at p
  | cons x xs ih =>
    change e.key.length ≤ max x.key.length (width xs)
    rcases mem_cons.mp p with rfl|m
    · exact Nat.le_max_left _ _
    · exact Nat.le_trans (ih m) (Nat.le_max_right _ _)

private theorem early {l : Text} {u v : Text} (q : h.atCp < back D l.length) :
    h.real D (l ++ u) → h.real D (l ++ v) := by
  intro p
  have b := width_bound (real_iff.mp p).1
  unfold back at q
  have le : h.stop ≤ l.length := by unfold Fact.stop; omega
  exact (small_append le).mpr ((small_append le).mp p)

theorem late {x y r : Text} (p : h.real D (x ++ r)) (le : x.length ≤ h.atCp) :
    (move x.length y.length h).real D (y ++ r) := by
  rw [real_iff, drop_append, drop_eq_nil_of_le le, nil_append] at p
  rw [real_iff]
  simp only [move, drop_append (l₁:=y),drop_eq_nil_of_le (Nat.le_add_right y.length _),
    nil_append,Nat.add_sub_cancel_left]
  exact p

private theorem later {cache : List Fact} {x y r : Text}
    (p : Exact cache D (x ++ r)) :
    h ∈ (cache.filter (fun k => decide (x.length ≤ k.atCp))).map (move x.length y.length) ↔
    h.real D (y ++ r) ∧ y.length ≤ h.atCp := by
  unfold Exact at p
  simp only [mem_map,mem_filter,decide_eq_true_eq,p]
  constructor
  · rintro ⟨k,⟨m,u⟩,rfl⟩
    exact ⟨late m u,Nat.le_add_right _ _⟩
  · rintro ⟨m,u⟩
    refine ⟨move y.length x.length h,⟨late m u,Nat.le_add_right _ _⟩,?_⟩
    simp [move,Nat.add_sub_of_le u]

theorem lex02 (D : Book) (l : Text) : D02 D l := by
  intro old new r cache p h
  unfold patch
  simp only [← length_append (as:=l),mem_eraseDups,mem_append,later p,mem_filter,
    decide_eq_true_eq,area_iff,p h]
  have bnd := Nat.le_add_right l.length new.length
  rw [← length_append] at bnd
  constructor
  · rintro ((⟨m,q⟩|⟨m,_⟩)|⟨m,_⟩)
    · rw [append_assoc] at m ⊢; exact early (by omega) m
    · exact m
    · exact m
  · intro m
    by_cases q : h.atCp < min l.length (back D l.length)
    · left; left; refine ⟨?_,q⟩
      rw [append_assoc] at m ⊢; exact early (by omega) m
    by_cases b : (l ++ new).length ≤ h.atCp
    · right; exact ⟨m,b⟩
    · left; right; exact ⟨m,by omega,by omega⟩
end RuleSpan.Lex
