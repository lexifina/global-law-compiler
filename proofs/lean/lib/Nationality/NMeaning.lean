import Nationality.Meaning
/-! National results (17 Dec 2026): the claim form,
frozen before any national theorem or the lemma that serves them. A country alone (code `k.code`,
every other country one code); a case touches it if born there or a parent is its national. -/
namespace Natl

def Touches (c : Nat) (x : Case) : Prop := x.b = c ∨ x.m = .nat c ∨ x.f = .nat c

/-- Under the law of country `k` alone (rules counted by `o`), a case that can happen and touches `k`
gets no nationality from `k` exactly when its representative `abs` is one of the listed `L`. -/
def NationalClaim (abs : List Country → Case → Case) (k : Country) (o : Opts) (L : List Case) : Prop :=
  ∀ x, WF x → Touches k.code x → (¬ Covered [k] o x ↔ abs [k] x ∈ L)

end Natl
