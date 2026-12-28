import Nationality.Worlds
import Nationality.Proof
/-! One birth that no country of a set covers: the general lemma behind the 125 statelessness proofs of
`defect/impossibility-or-no-valid-assignment/Defects.lean`. `Uncovered cs o b m f x`: the birth `x` can happen, is in
country `b`, to a mother `m` and a father `f`, and no country of `cs` grants nationality by a rule that `o` counts. -/
namespace Natl

def Uncovered (cs : List Country) (o : Opts) (b : Nat) (m f : PN) (x : Case) : Prop :=
  WF x ∧ (x.b = b ∧ x.m = m ∧ x.f = f) ∧ ¬ Covered cs o x

def chkUncovered (cs : List Country) (o : Opts) (b : Nat) (m f : PN) (x : Case) : Bool :=
  wfB x && (decide (x.b = b ∧ x.m = m ∧ x.f = f) && !coveredB cs o x)

/-- The check answers yes exactly when the birth is uncovered. -/
theorem uncovered_iff (cs : List Country) (o : Opts) (b : Nat) (m f : PN) (x : Case) :
    chkUncovered cs o b m f x = true ↔ Uncovered cs o b m f x := by
  unfold chkUncovered Uncovered
  rw [Bool.and_eq_true, Bool.and_eq_true, decide_eq_true_eq, wf_iff, Bool.not_eq_true', ← covered_iff,
    Bool.not_eq_true]

theorem uncovered {cs : List Country} {o : Opts} {b : Nat} {m f : PN} {x : Case}
    (h : chkUncovered cs o b m f x = true) : Uncovered cs o b m f x := (uncovered_iff _ _ _ _ _ _).mp h

theorem Uncovered.gap {cs : List Country} {o : Opts} {b : Nat} {m f : PN} {x : Case} (h : Uncovered cs o b m f x) :
    ∃ x, WF x ∧ (x.b = b ∧ x.m = m ∧ x.f = f) ∧ ¬ Covered cs o x := ⟨x, h⟩

/-- Fewer countries or fewer rules leave the birth uncovered too. -/
theorem Uncovered.mono {cs cs' : List Country} {o : Opts} {b : Nat} {m f : PN} {x : Case} (hs : Sub cs cs')
    (h : Uncovered cs' o b m f x) : Uncovered cs o b m f x := ⟨h.1, h.2.1, fun c => h.2.2 (c4 cs cs' o x hs c)⟩

/-- Counting fewer kinds of rule: a case uncovered with safeguards and options counted has no plain grant either. -/
theorem Uncovered.notPlain {cs : List Country} {o : Opts} {b : Nat} {m f : PN} {x : Case}
    (h : Uncovered cs o b m f x) : ¬ Plain cs o x := fun ⟨k, hk, r, hr, hc, hs, hh⟩ =>
  h.2.2 ⟨k, hk, r, hr, hc, (holds_os k.code x False (¬ Plain cs o x) r.cond (fun hm => hs (Or.inr hm))).mp hh⟩

end Natl
