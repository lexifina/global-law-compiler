import FMA

/-! glc-prov: method. The linear certificates of `Compose.Lia` prove that a guard cannot hold. These examples show that
they are sound and not complete: some impossible guards have no certificate of the plain kind, and some none after
one split either. A refused certificate is therefore never evidence that a guard can hold. -/

namespace Compose.Lia

/-- 2x = 1. -/
def odd : Guard := .eq (.mul 2 (.var 0)) (.lit 1)
/-- 2x + 2y = 1. -/
def odd2 : Guard := .eq (.add (.mul 2 (.var 0)) (.mul 2 (.var 1))) (.lit 1)

/-- A combination that is refused is a constant sum above zero in every environment. -/
theorem dead_total {rs : Branch} {h : Hint} (ok : dead rs h = true) : ∃ c, 0 < c ∧ ∀ a, total a (combine rs h) = c := by
  unfold dead at ok; dsimp only at ok; split at ok
  · contradiction
  · rename_i v e; exact ⟨v,by simpa using ok,fun a => reduce_ok a _ _ _ e⟩

/-- Every combination of two rows is a sum of whole multiples of the two. -/
theorem combine_two (r s : Row) (h : Hint) : ∃ m n : Int, ∀ a, total a (combine [r,s] h) =
    m * (r.1.eval a - r.2.eval a) + n * (s.1.eval a - s.2.eval a) := by
  induction h with
  | nil => exact ⟨0,0,fun a => by simp [combine,total]⟩
  | cons k ks ih =>
    obtain ⟨j,w⟩ := k; obtain ⟨m,n,e⟩ := ih
    match j with
    | 0 => exact ⟨m+w,n,fun a => by simp [combine,total_append,Term.linear,e a,Int.add_mul,Int.mul_sub,Int.neg_mul]; omega⟩
    | 1 => exact ⟨m,n+w,fun a => by simp [combine,total_append,Term.linear,e a,Int.add_mul,Int.mul_sub,Int.neg_mul]; omega⟩
    | j+2 => exact ⟨m,n,fun a => by simp [combine,e a]⟩

/-- The same for three rows. -/
theorem combine_three (r s t : Row) (h : Hint) : ∃ m n l : Int, ∀ a, total a (combine [r,s,t] h) =
    m * (r.1.eval a - r.2.eval a) + n * (s.1.eval a - s.2.eval a) + l * (t.1.eval a - t.2.eval a) := by
  induction h with
  | nil => exact ⟨0,0,0,fun a => by simp [combine,total]⟩
  | cons k ks ih =>
    obtain ⟨j,w⟩ := k; obtain ⟨m,n,l,e⟩ := ih
    match j with
    | 0 => exact ⟨m+w,n,l,fun a => by simp [combine,total_append,Term.linear,e a,Int.add_mul,Int.mul_sub,Int.neg_mul]; omega⟩
    | 1 => exact ⟨m,n+w,l,fun a => by simp [combine,total_append,Term.linear,e a,Int.add_mul,Int.mul_sub,Int.neg_mul]; omega⟩
    | 2 => exact ⟨m,n,l+w,fun a => by simp [combine,total_append,Term.linear,e a,Int.add_mul,Int.mul_sub,Int.neg_mul]; omega⟩
    | j+3 => exact ⟨m,n,l,fun a => by simp [combine,e a]⟩

/-- `certificate` has no converse: 2x = 1 is impossible in whole numbers and no list of multipliers shows it. -/
theorem certificate_incomplete : (∀ a c, ¬ odd.holds a c) ∧ ∀ hs, verify odd hs = false := by
  refine ⟨fun a c h => by simp only [odd,Guard.holds,Term.eval] at h; omega,fun hs => ?_⟩
  rw [Bool.eq_false_iff]; intro ok
  match hs with
  | [] => simp [verify,odd,Guard.compile,unfoldRows,join,accepts] at ok
  | h::t =>
    have d : dead [(.mul 2 (.var 0),.lit 1),(.lit 1,.mul 2 (.var 0))] h = true := by
      simp [verify,odd,Guard.compile,unfoldRows,join,accepts] at ok; exact ok.1
    obtain ⟨k,p,e⟩ := dead_total d; obtain ⟨m,n,f⟩ := combine_two _ _ h
    have u := (f ⟨fun _ => 0,fun _ => false⟩).symm.trans (e _)
    have v := (f ⟨fun _ => 1,fun _ => false⟩).symm.trans (e _)
    simp [Term.eval] at u v; omega

/-- `splitCert` has no converse: 2x + 2y = 1 is impossible in whole numbers, and it stays without a certificate
after any split of any one variable at any number. -/
theorem split_incomplete : (∀ a c, ¬ odd2.holds a c) ∧
    ∀ i n hs, verify (.both odd2 (.le (.var i) (.lit n))) hs = false := by
  refine ⟨fun a c h => by simp only [odd2,Guard.holds,Term.eval] at h; omega,fun i n hs => ?_⟩
  rw [Bool.eq_false_iff]; intro ok
  match hs with
  | [] => simp [verify,odd2,Guard.compile,unfoldRows,join,accepts] at ok
  | h::t =>
    have d : dead [(.add (.mul 2 (.var 0)) (.mul 2 (.var 1)),.lit 1),
        (.lit 1,.add (.mul 2 (.var 0)) (.mul 2 (.var 1))),(.var i,.lit n)] h = true := by
      simp [verify,odd2,Guard.compile,unfoldRows,join,accepts] at ok; exact ok.1
    obtain ⟨k,p,e⟩ := dead_total d; obtain ⟨m,l,q,f⟩ := combine_three _ _ _ h
    have at_ (g : Nat → Int) := (f ⟨g,fun _ => false⟩).symm.trans (e _)
    have u := at_ fun _ => 0
    have v := at_ fun j => if j = i then 1 else if i = 0 ∧ j = 1 ∨ i = 1 ∧ j = 0 then -1 else 0
    have w := at_ fun j => if j = i then 0 else 1
    have z := at_ fun j => if j = i then 0 else if j ≤ 1 then 1 else 0
    simp only [Term.eval] at u v w z
    have zero (e : q = 0) (g : q*n = -k) : False := by rw [e,Int.zero_mul] at g; omega
    match i with
    | 0 => simp [Int.mul_sub,Int.mul_neg] at u v w z; exact zero (by omega) (by omega)
    | 1 => simp [Int.mul_sub,Int.mul_neg] at u v w z; exact zero (by omega) (by omega)
    | i+2 =>
      simp [Int.mul_sub,Int.mul_neg] at u v w z; exact zero (by omega) (by omega)

end Compose.Lia
