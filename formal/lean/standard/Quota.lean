import Roster
namespace Roster
open Row Trade

/- Signed scores attached separately to every position. Even two identical
   rows may be scored differently. Additive monotone cut. -/
def score (ws : List Int) (f : Pick) : Table → Int :=
  match ws with
  | [] => fun _ => 0
  | w :: tail => fun xs => match xs with
    | [] => 0
    | x :: rest => (if f x then w else 0) + score tail f rest

theorem mass {xs : Table} (ok : xs.all valid) (ws : List Int) :
    score ws p xs + score ws q xs = score ws r xs + score ws t xs := by
  induction ws generalizing xs with
  | nil => rfl
  | cons w ws ih =>
    cases xs with
    | nil => rfl
    | cons x xs =>
      simp only [List.all_cons, Bool.and_eq_true] at ok
      have e := ok.1
      simp only [valid, Bool.and_eq_true, equalUse, beq_iff_eq] at e
      have z : ∀ f : Pick, (if f x then w else 0) = (f x).toNat * w := by
        intro f; cases f x <;> simp [Bool.toNat]
      have h := congrArg (fun a : Nat => (a:Int)*w) e.2
      simp only [Int.natCast_add, Int.add_mul] at h
      simp only [score, z]
      specialize ih ok.2
      omega

theorem impossible {xs : Table} (h : test xs) (ws : List Int) (threshold : Int) :
    ¬ ∀ f : Pick, accept xs f ↔ threshold ≤ score ws f xs := by
  intro g
  simp only [test, Bool.and_eq_true, Bool.not_eq_true'] at h
  obtain ⟨⟨⟨⟨ok,hp⟩,hq⟩,hr⟩,ht⟩ := h
  have e := mass ok ws
  have a := (g p).mp hp
  have b := (g q).mp hq
  have c : ¬ threshold ≤ score ws r xs := fun H => by have := (g r).mpr H; simp [hr] at this
  have d : ¬ threshold ≤ score ws t xs := fun H => by have := (g t).mpr H; simp [ht] at this
  omega

#print axioms mass
#print axioms impossible
end Roster
