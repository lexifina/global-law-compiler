-- proof-id: pf-d3f3ad88d6f5
/- No law is encoded here. The four published checks (numbering, bounds, calendar, weekday) flag an input iff it has the deviation
that the check describes. Every statement is an exact iff. -/
import CertificateTheorems
import Numbering
import Bounds
import Calendar
import Week
open Juris
theorem Numbering.correct (x : Numbering.Input) : Numbering.flag x = true ↔ Numbering.deviation x := by
  rw [Numbering.flag,Bool.or_eq_true,doubled_spec,jump_spec]; rfl
theorem Bounds.correct (x : Bounds.Input) : Bounds.flag x = true ↔ Bounds.deviation x :=
  pair_cells_spec _ _ _ _
theorem Calendar.correct (x : Calendar.Input) : Calendar.flag x = true ↔ Calendar.deviation x :=
  calendar_spec _ _ _
theorem Week.correct (x : Week.Input) : Week.flag x = true ↔ Week.deviation x :=
  weekday_spec _ _ _ _ x.2.2.2.isLt

/-! Controls: inputs without the deviation are not flagged, and those with it are. -/
example : Numbering.flag [1,2,3] = false ∧ Numbering.flag [1,3] = true ∧ Numbering.flag [1,1] = true := by decide
example : Bounds.flag (0,9,10,20) = false ∧ Bounds.flag (0,9,11,20) = true ∧ Bounds.flag (0,10,10,20) = true := by decide
example : Calendar.flag (2000,2,29) = false ∧ Calendar.flag (1900,2,29) = true := by decide
