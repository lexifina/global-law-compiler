-- proof-id: pf-0e75cc6a5784
import Base
import WllLemmas.LocalShare
namespace IS
-- 110 “telja saman atkvæðatölur þeirra á landinu öllu” (39e linked by party)
def total (x : Poll) := (districts.map (valid x)).sum
def score (x : Poll) (p : Party) := (districts.map fun d =>
  if org d p.2 = p then x.votes d p.2 else 0).sum
-- 110(1) “koma ein til álita ... a.m.k. fimm af hundraði af gildum atkvæðum”
-- Constitution 31 “þó ein ... minnst fimm af hundraði”. No rounding.
def eligible (x : Poll) (p : Party) := 5 * total x ≤ 100 * score x p
-- 110.2.2–3 “þau tvö sæti hvers framboðslista ... í kjördæmi”, “úthluta
-- jöfnunarsæti til hans”; 111 “þess kjördæmis þar sem þeir eru í framboði”.
def listed (d : D) (p : Party) := org d p.2 = p
-- Arbitrary final recipients, including repetitions. Necessary conditions only.
abbrev Awards := D → List Party
-- 110.2.5–7 “hlutfallstölur allra lista í því kjördæmi felldar niður”;
-- “þar til lokið er úthlutun allra jöfnunarsæta, sbr. 2. mgr. 9. gr.”
def complete (a : Awards) := ∀ d, (a d).length = adj d
def localOnly (a : Awards) := ∀ d p, p ∈ a d → listed d p
def national (x : Poll) (a : Awards) := ∀ d p, p ∈ a d → eligible x p
-- 110.2.4 “hluta um röð”; .6 “fella niður allar landstölur þeirra”:
-- even ignoring priority, cancellation and lot, no choice works.
theorem conflict (x : Poll) (d : D) (small : 100 * valid x d < 5 * total x)
    (bound : ∀ p, listed d p → score x p ≤ valid x d)
    (a : Awards) (doneAll : complete a) (loc : localOnly a) (natl : national x a) : False := by
  apply WllLemmas.LocalShare.obstruction (listed d) (score x) _ _ _ _ small bound
    (fun p => p ∈ a d) _ (loc d) (natl d)
  have h := doneAll d
  cases e : a d with
  | nil => rw [e] at h; simp [adj] at h; split at h <;> contradiction
  | cons p ps => exact ⟨p, List.mem_cons_self⟩
-- Check all four parties, including genuine eligible parties elsewhere.
theorem exampleFacts : total sample = 168000 ∧ eligible sample (false,true) ∧
    eligible sample (false,false) ∧ valid sample 0 = 8000 := by
  unfold eligible; decide +kernel
theorem noResult (a : Awards) : ¬ (complete a ∧ localOnly a ∧ national sample a) := by
  rintro ⟨h,l,n⟩
  apply conflict sample 0 _ _ a h l n
  · decide +kernel
  · rintro ⟨u,v⟩; cases u <;> cases v <;> unfold listed <;> decide +kernel
#print axioms admissible
#print axioms exampleFacts
#print axioms conflict
#print axioms noResult
/-- Control: with 16,000 votes for each list in every district the lists standing only in the north-west pass the
national five per cent, so the adjustment seat there can be given. -/
theorem control : eligible { sample with votes := fun _ _ => 16000 } (true, true) := by
  unfold eligible; decide +kernel
/-- Exact, every poll: the adjustment seats can all be given iff every district that has one has a list whose party
passes the national five per cent. -/
theorem result_iff (x : Poll) : (∃ a, complete a ∧ localOnly a ∧ national x a) ↔
    ∀ d, 0 < adj d → ∃ p, listed d p ∧ eligible x p := by
  constructor
  · rintro ⟨a, h, l, n⟩ d pos
    cases e : a d with
    | nil => have := h d; rw [e] at this; simp only [List.length_nil] at this; omega
    | cons p _ => exact ⟨p, l d p (e ▸ List.mem_cons_self), n d p (e ▸ List.mem_cons_self)⟩
  · intro h
    have each : ∀ d, ∃ ps : List Party, ps.length = adj d ∧ ∀ p ∈ ps, listed d p ∧ eligible x p := fun d => by
      by_cases pos : 0 < adj d
      · obtain ⟨p, hp⟩ := h d pos
        exact ⟨List.replicate (adj d) p, List.length_replicate, fun q hq => List.eq_of_mem_replicate hq ▸ hp⟩
      · exact ⟨[], by simp only [List.length_nil]; omega, fun _ hp => nomatch hp⟩
    exact ⟨fun d => (each d).choose, fun d => (each d).choose_spec.1,
      fun d p hp => ((each d).choose_spec.2 p hp).1, fun d p hp => ((each d).choose_spec.2 p hp).2⟩
#print axioms result_iff
end IS
#print axioms IS.control
