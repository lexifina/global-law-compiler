import Juris
open Juris
set_option maxRecDepth 4096
set_option maxHeartbeats 1000000
-- Extract the proposition to the RIGHT of a proved equivalence from a Boolean program.
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
theorem checked {b : Bool} {P : Prop} {cert : b = true ↔ P} {sign : Bool} (h : b = sign) :
    verifiedClaim cert sign := by
  cases sign <;> simp [verifiedClaim,←cert,h]
#print axioms checked


example := checked (cert:=weekday_spec 2009 7 14 1 (by decide)) (sign:=false) (by decide)

