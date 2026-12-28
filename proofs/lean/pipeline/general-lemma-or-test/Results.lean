-- proof-id: pf-e28a7f8ac438
-- The text behind each theorem is in formal/admission/repair/README.md, table 2.
import Juris
open Juris
-- Extract the proposition to the RIGHT of a proved equivalence from a Boolean program.
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
theorem checked {b : Bool} {P : Prop} {cert : b = true ↔ P} {sign : Bool} (h : b = sign) :
    verifiedClaim cert sign := by
  cases sign <;> simp [verifiedClaim,←cert,h]
#print axioms checked
theorem q_dbbb825024cf6f8ffb7f3994be4fa9230e7a50e3378abf89d176b15308e1411c : verifiedClaim (ages_spec 18 18) false := by
  apply checked; decide +kernel
#print axioms q_dbbb825024cf6f8ffb7f3994be4fa9230e7a50e3378abf89d176b15308e1411c
theorem q_80d25aa7b2a0e4e6081888f900759993a81703ecccaf75a89cb35b186130448f : verifiedClaim (ages_spec 18 18) false := by
  apply checked; decide +kernel
#print axioms q_80d25aa7b2a0e4e6081888f900759993a81703ecccaf75a89cb35b186130448f
theorem q_bea100902c9f8663bec597a6cc57b78fd8e9134ad250c7a99a8bfcb52dc24956 : verifiedClaim (ages_spec 21 21) false := by
  apply checked; decide +kernel
#print axioms q_bea100902c9f8663bec597a6cc57b78fd8e9134ad250c7a99a8bfcb52dc24956
theorem q_e411db1091d50b704889b434852f51359307c2515e6895e955d14b9560ae5713 : verifiedClaim (ages_spec 40 40) false := by
  apply checked; decide +kernel
#print axioms q_e411db1091d50b704889b434852f51359307c2515e6895e955d14b9560ae5713
theorem q_f71bd08a1874f9697f6ad3ab454d7954a027fc791c4bb5b9781981a9e71c3699 : verifiedClaim (ages_spec 21 21) false := by
  apply checked; decide +kernel
#print axioms q_f71bd08a1874f9697f6ad3ab454d7954a027fc791c4bb5b9781981a9e71c3699
theorem q_697ae59955de26c3d1a2e14af6d02cae55c7b75e66188dc48854547e330fb3a8 : verifiedClaim (limit_spec (50000000) (50000000)) false := by
  apply checked; decide +kernel
#print axioms q_697ae59955de26c3d1a2e14af6d02cae55c7b75e66188dc48854547e330fb3a8
theorem q_0b40ff2d18ad01bf7d303ab1c0207809b98b42385d437842814639a63d496f82 : verifiedClaim (limit_spec (5000000) (50000000)) false := by
  apply checked; decide +kernel
#print axioms q_0b40ff2d18ad01bf7d303ab1c0207809b98b42385d437842814639a63d496f82
theorem q_e6b2ce397df86c905ab9e23c631f6fd78411a9af1d056d29d7c67526b3317803 : verifiedClaim (limit_spec (50000000) (50000000)) false := by
  apply checked; decide +kernel
#print axioms q_e6b2ce397df86c905ab9e23c631f6fd78411a9af1d056d29d7c67526b3317803
theorem q_76db5e98104984dc3ac65645fff434cc6ab964c7ae1e3748d8d053995ce22903 : verifiedClaim (limit_spec (50000000) (50000000)) false := by
  apply checked; decide +kernel
#print axioms q_76db5e98104984dc3ac65645fff434cc6ab964c7ae1e3748d8d053995ce22903
theorem q_cb523a41ae0cfb6c59c76996456698b56a52893c8f4a899375a93a4bec6dfae3 : verifiedClaim (limit_spec (50000000) (50000000)) false := by
  apply checked; decide +kernel
#print axioms q_cb523a41ae0cfb6c59c76996456698b56a52893c8f4a899375a93a4bec6dfae3
theorem q_3e79e9fb7d98df2ceb8036f1e8b35e9c3ab9395b4ee5a3e27c3efc9881877697 : verifiedClaim (limit_spec (50000000) (50000000)) false := by
  apply checked; decide +kernel
#print axioms q_3e79e9fb7d98df2ceb8036f1e8b35e9c3ab9395b4ee5a3e27c3efc9881877697

/-! Controls: all recorded answers above are negative, so these show that the same step does find a planted fault. -/
example : verifiedClaim (ages_spec 18 21) true := by
  apply checked; decide +kernel
example : verifiedClaim (limit_spec 50000001 50000000) true := by
  apply checked; decide +kernel
