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
end Traffic
