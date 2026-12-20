-- proof-id: pf-d3f3ad88d6f5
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
