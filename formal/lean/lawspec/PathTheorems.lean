import Extra
import CertificateTheorems
open Juris
namespace Extra

theorem parseFlatten (es : Links) : edges (flatten es) = some es := by
  induction es with
  | nil => rfl
  | cons p es ih =>
    change (edges (flatten es)).map ((p.1,p.2) :: ·) = _
    rw [ih]; rfl

theorem flattenParse (xs : List Int) (es : Links) (ok : edges xs = some es) : flatten es = xs := by
  match xs with
  | [] => simp [edges] at ok; subst es; rfl
  | [_] => simp [edges] at ok
  | x::y::xs =>
    simp only [edges] at ok
    cases h : edges xs with
    | none => simp [h] at ok
    | some rest =>
      simp [h] at ok
      subst es
      change x::y::flatten rest = _
      rw [flattenParse xs rest h]

theorem unique (xs : List Int) (es : Links) : edges xs = some es ↔ flatten es = xs := by
  constructor
  · exact flattenParse xs es
  · intro h; rw [← h, parseFlatten]

theorem twelve (xs : List Int) (b : Bool) : vote (12::xs) = some b ↔ paths xs b := by
  rcases xs with _|⟨m,_|⟨i,_|⟨j,_|⟨n,ys⟩⟩⟩⟩ <;> simp only [vote, paths] <;> try simp
  simp only [route, ← unique]
  split
  · simp; omega
  · rename_i hn
    have h : 1 ≤ n ∧ n ≤ 512 := by omega
    rw [and_iff_right h.1, and_iff_right h.2]
    cases hs : edges (ys.take (2 * n.toNat)) with
    | none => simp
    | some es =>
      simp [witness]
      by_cases mode : m = 0
      · simp [mode,and_assoc,eq_comm]
      · simp [mode,and_assoc]
        grind

theorem positive (m i j : Int) (es : Links) (ks : List Nat) (live : List Int)
    (h : witness m i j es ks live true) :
    (m = 0 ∧ Walk es i j ∧ j ∉ live) ∨
    (m = 1 ∧ live = [] ∧ ∃ a b, (a,b) ∈ es ∧ Walk es b a) := by
  unfold witness at h
  split at h
  · exact .inl ⟨by assumption, endCert_sound es i j ks live h.symm⟩
  · exact .inr ⟨h.1,h.2.1,cycleCert_sound es i j ks h.2.2.symm⟩

theorem routeSound (m i j n : Int) (ys : List Int) (h : vote (12::m::i::j::n::ys) = some true) :
    ∃ es, flatten es = ys.take (2*n.toNat) ∧ es.length = n.toNat ∧
      ((m = 0 ∧ Walk es i j ∧ j ∉ (ys.drop (2*n.toNat)).drop n.toNat) ∨
       (m = 1 ∧ ∃ a b, (a,b) ∈ es ∧ Walk es b a)) := by
  rw [twelve] at h
  simp only [paths] at h
  obtain ⟨_,_,es,flat,count,_,_,w⟩ := h
  refine ⟨es,flat,count,?_⟩
  rcases positive _ _ _ _ _ _ w with ⟨zero,walk,miss⟩|⟨one,_,cycle⟩
  · exact .inl ⟨zero,walk,by simpa only [ite_eq_left zero] using miss⟩
  · exact .inr ⟨one,cycle⟩
end Extra
