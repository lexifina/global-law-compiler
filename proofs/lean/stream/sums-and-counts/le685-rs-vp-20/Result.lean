-- proof-id: pf-f86b75603573
import Poll
import MandatoryRoster
set_option maxRecDepth 16000
set_option maxHeartbeats 12000000
namespace Assembly
-- First sitting day 12; all mandates confirmed and oath taken; secretary
-- continues at least through counting; no assumption about later appointment.
def exampleStart : Start :=
  ⟨2,12,fun m => (m,party m),fun m => (m,party m),12,fun _ => true,id,
   fun _ _ => true,100,2,5000,4510⟩
def election : Poll :=
  ⟨exampleStart,100,100,[writeFor 103 60 1700,writeFor 101 0 1700,writeFor 102 30 1700],
   [101,102,103],fun m => if m < 90 then [1,2] else if m < 175 then [1,3] else [2,3],
   fun _ => false,fun m => callAt m + 5⟩
-- Before applying the automatic declaration a full two-person roster fits.
theorem lawfulInput : base election = true := by decide +kernel
theorem countOnly : fits election [101,102] := by unfold fits; decide +kernel
theorem ballots : (totals election 101,totals election 102,totals election 103) =
    (175,165,160) := by decide +kernel
theorem ruleOnly : declaration election [101,102,103] := by
  have H : mandatory election = [101,102,103] := by decide +kernel
  unfold declaration; rw [H]; exact fun _ h => h
theorem invalidExamples :
    valid {election with marks := fun _ => []} 0 = false ∧
    valid {election with marks := fun _ => [1,2,3]} 0 = false ∧
    valid {election with unclear := fun _ => true} 0 = false := by decide +kernel
#print axioms ruleOnly
#print axioms invalidExamples
-- Arbitrary (even partially vacant) assignments and continuations, not only
-- those selecting the two largest totals. The contradiction is at first count.
theorem noReturn (p : Poll) (eligible : base p = true)
    (over : p.s.count < (mandatory p).length) (rounds : List (List Nat)) :
    ¬ outcome p rounds := by
  intro h
  obtain ⟨r,_,_,cap,rule⟩ := h
  have distinct : p.printed.Nodup := by
    simp only [base, nominations, Bool.and_eq_true, decide_eq_true_eq] at eligible
    exact eligible.1.1.2.2
  exact WllLemmas.MandatoryRoster.excess (mandatory p) p.s.count
    (distinct.filter _) over r cap rule
-- Even taking any mismatch to trigger a repeat, no places or names remain.
theorem remaining : next election (mandatory election) = (0,[]) := by decide +kernel
theorem concrete (rounds : List (List Nat)) : ¬ outcome election rounds :=
  noReturn election lawfulInput (by decide +kernel) rounds
#print axioms lawfulInput
#print axioms countOnly
#print axioms ballots
#print axioms noReturn
#print axioms remaining
#print axioms concrete
end Assembly
