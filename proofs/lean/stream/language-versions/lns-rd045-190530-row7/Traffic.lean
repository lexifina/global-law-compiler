-- proof-id: pf-db63e545cde5
import WllLemmas.Reach
namespace Traffic
-- 24 July 2014, Bucharest: “mindegyik szöveg egyaránt hiteles”;
-- “toate textele fiind egal autentice”. Same E38/2-E39/1, annex 7.
-- Art 1(2) “áthaladó forgalom jellegéről ... Mellékletben előírtaknak megfelelően”
-- and “caracterul traficului ... în conformitate cu anexa”. Classify freight
-- at the existing crossing; not actual entry or use of the bicycle path.
-- kg is the common applicable mass in whole kg (one tonne = 1000 kg).
-- HU p:00sq8rp1c “személy- és teherforgalom 7,5 t-ig”
def hu (kg : Nat) : Prop := kg ≤ 7500
-- RO p:01zzny116 “trafic de persoane şi marfă până” / “la 3,5 t”
def ro (kg : Nat) : Prop := kg ≤ 3500

theorem gap (kg : Nat) : (¬ (ro kg ↔ hu kg)) ↔ 3500 < kg ∧ kg ≤ 7500 := by
  simpa [ro, hu] using Reach.band False True kg 3500 7500 (by decide)

theorem first : hu 3501 ∧ ¬ ro 3501 ∧ ∀ k < 3501, (ro k ↔ hu k) := by
  unfold hu ro
  refine ⟨by decide, by decide, ?_⟩
  intro k hk
  omega
#print axioms gap
#print axioms first
/-- Control: with 7,5 t in the Romanian text too, the two texts agree for every vehicle. -/
theorem same_limit_control (kg : Nat) : kg ≤ 7500 ↔ hu kg := Iff.rfl
#print axioms same_limit_control
/-- Exact, any two limits: the texts agree on every vehicle iff the limits are the same figure. -/
theorem agree_iff (r h : Nat) : (∀ kg : Nat, kg ≤ r ↔ kg ≤ h) ↔ r = h :=
  ⟨fun a => Nat.le_antisymm ((a r).1 (Nat.le_refl r)) ((a h).2 (Nat.le_refl h)), fun e _ => by rw [e]⟩
#print axioms agree_iff
end Traffic
