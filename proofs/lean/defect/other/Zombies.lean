-- proof-id: pf-6cf728cae41b
import Precedent
/-
  Defect theorems for provisions a binding ruling has struck and that our held copy prints with no trace.
  Each is an instance of Precedent.annul_dead / annul_before: whatever the printed words are read to mean
  (the rule `r` is arbitrary), from the ruling's date they apply to no case.
-/
namespace Precedent.Zombies
open Precedent
variable {C : Type}

/-- Germany, StGB § 217: declared incompatible with the Basic Law and void, 26 Feb 2020 (2 BvR 2347/15 and others).
    Still printed; the official page carries a footnote, our copy none. -/
theorem de_stgb_217_dead (r : Rule C) (c : C) (d : Int) (h : 20200226 ≤ d) : ¬ annul r 20200226 c d :=
  annul_dead r h c

/-- Colombia, Ley 1450 de 2011 art. 56 no. 1, last sentence: declared inexequible by C-206-25 with effects
    deferred one year from publication of the full text (day `D`, not stated on the official page).
    Until `D` the sentence still applies; from `D` it applies to no case. -/
theorem co_ley1450_56_deferred (r : Rule C) (c : C) (D d : Int) :
    (d < D → (annul r D c d ↔ r c d)) ∧ (D ≤ d → ¬ annul r D c d) :=
  ⟨fun h => annul_before r h c, fun h => annul_dead r h c⟩

end Precedent.Zombies
