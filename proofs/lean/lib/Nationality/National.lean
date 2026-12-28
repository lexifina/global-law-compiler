import Nationality.Proof
import Nationality.NMeaning
/-! The global checker adopted into national results: one lemma, then one kernel-computed instance
per country reading (generated files Nat_*.lean). -/
namespace Natl

def touchesB (c : Nat) (x : Case) : Bool := x.b == c || x.m == .nat c || x.f == .nat c

/-- The national list, computed by the proved checker. -/
def nationalList (k : Country) (o : Opts) : List Case := (check [k] o).filter (touchesB k.code)

theorem national_of_eq (k : Country) (o : Opts) (L : List Case) (h : nationalList k o = L) :
    NationalClaim absCase k o L := by
  intro x hw ht
  rw [c5 [k] o x hw, ← h, nationalList, List.mem_filter]
  have hD : k.code ∈ codes [k] := by simp [codes]
  have ho := other_not_mem [k]
  have ht' : touchesB k.code (absCase [k] x) = true := by
    rcases ht with hb | hm | hf
    · simp [touchesB, absCase, absCode_eq hD ho, hb]
    · simp [touchesB, absCase, absPN_nat hD ho, hm]
    · simp [touchesB, absCase, absPN_nat hD ho, hf]
  exact ⟨fun h1 => ⟨h1, ht'⟩, fun h1 => h1.1⟩

def oSg : Opts := ⟨true, false⟩

/-- Lean literal of a case, for generated theorem files. -/
def pnLit : PN → String
  | .nat c => s!"(.nat {c})"
  | .stateless => ".stateless"
  | .unknown => ".unknown"
def caseLit (x : Case) : String :=
  s!"⟨{pnLit x.m}, {pnLit x.f}, {x.b}, {x.pm}, {x.pf}, {x.married}, {x.paternity}, {x.mDesc}, {x.fDesc}, {x.mRes}, {x.fRes}, {x.reg}⟩"

end Natl
