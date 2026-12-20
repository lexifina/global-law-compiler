import SafetyD
import PatchD
import ExtendedD
import SeamD
namespace RuleSpan.Lex
open List
variable {D : Book} {s u : Text} {h : Fact}

private theorem crosses (p : h.real D (s ++ u)) (i : h.atCp ≤ s.length) (l : s.length < h.stop) :
    s.drop h.atCp <+: h.entry.key := by
  have q := (real_iff.mp p).2.2
  rw [drop_append_of_le_length i] at q
  apply nested (prefix_append _ u) q
  rw [length_drop]; unfold Fact.stop at l; omega

private theorem persists {v : Text} {n : Nat} (p : h.real D (s ++ u)) (i : h.atCp + n < s.length)
    (q : ¬ ∃ k, k + n < s.length ∧ s.length < k + h.entry.key.length ∧ s.drop k <+: h.entry.key) :
    h.real D (s ++ v) := by
  have m : h.stop ≤ s.length := Nat.le_of_not_lt fun b =>
    q ⟨h.atCp,i,b,crosses p (by omega) b⟩
  exact (small_append m).mpr ((small_append m).mp p)

theorem lex03 (D : Book) (s : Text) : D03a D s := by
  intro e m n
  constructor
  · rintro p ⟨i,l,a,u,y⟩
    have z : e.key ≠ [] := fun t => by simp [t] at a; omega
    have w : (Fact.mk i e).real D (s ++ u) := by
      rw [real_iff]; refine ⟨m,z,?_⟩
      change e.key <+: (s ++ u).drop i
      rw [drop_append_of_le_length (by omega : i ≤ s.length), y];exact prefix_refl _
    have b := (Fact.bound ((p _ rfl l u []).mp w)).2
    simp only [Fact.stop,append_nil] at b; omega
  · intro q h r l u v; subst e
    exact ⟨fun p => persists p l q, fun p => persists p l q⟩

theorem lex08 (D : Book) (s : Text) : D08a D s := by
  intro u m
  constructor
  · rintro p ⟨e,d,a,b,y,l,t,⟨r,k⟩,q⟩; subst s
    have h : (Fact.mk r.length e).real D (r ++ a ++ u) := by
      rw [real_iff]; refine ⟨d,?_,?_⟩
      · change e.key ≠ []; simp [t,y]
      · change e.key <+: (r ++ a ++ u).drop r.length
        rw [append_assoc,drop_left,t,prefix_append_right_inj]; exact q
    have := positiveLen y
    have w := p _ (found.mpr h) (by simp [length_append,this])
    simp only [Fact.stop,t,length_append] at w; omega
  · intro q h p i
    have w := found.mp p
    apply Nat.le_of_not_lt; intro l
    obtain ⟨b,t⟩ := crosses w (by omega) (by omega)
    have a := (real_iff.mp w).2.2
    rw [drop_append_of_le_length (Nat.le_of_lt i),← t,prefix_append_right_inj] at a
    apply q
    refine ⟨_,(real_iff.mp w).1,_,b,?_,?_,t.symm,drop_suffix h.atCp s,a⟩
    · intro m; have := congrArg List.length m; rw [length_drop,length_nil] at this; omega
    · unfold Fact.stop at l; rw [← t,length_append,length_drop] at l; omega
end RuleSpan.Lex
