-- proof-id: pf-bac4bc99c220
/-
IMPROVER #11 (19 Dec 2026). Netherlands, Kieswet arts P 5 - P 7 (Tweede Kamer), lead le142-1.

`quota := total / seats` (Nat floor division), `eligible i := quota ≤ votes i`, `initial i := votes i / quota`;
theorem blocked : ¬ firstStep.
Official text: BWBR0004627 2026-10-01_0 (latest item, XML fetched 19 Dec 2026, sha256 9984f3fb...):
P 5 "deelt de som van de stemcijfers van alle lijsten door het aantal te verdelen zetels ... quotiënt ... kiesdeler";
P 6 "Zoveel maal als de kiesdeler is begrepen in het stemcijfer van een lijst wordt aan die lijst een zetel toegewezen";
P 7(2) "komen bij deze toewijzing niet in aanmerking lijsten waarvan het stemcijfer lager is dan de kiesdeler".
The kiesdeler is an exact quotient, not rounded: here every comparison is cross-multiplied (v < T/S ⇔ v*S < T).
-/
namespace Improver11

def S : Nat := 150   -- Grondwet art. 51(2): honderdvijftig leden

/-- P 7(2): not lower than the kiesdeler T/S, exactly -/
def eligible (T v : Nat) : Prop := T ≤ v * S
/-- every list's stemcijfer is lower than the kiesdeler -/
def blocked (vs : List Nat) : Prop := ∀ v ∈ vs, v * S < vs.sum

instance (vs : List Nat) : Decidable (blocked vs) := by unfold blocked; infer_instance

theorem blocked_iff_none_eligible (vs : List Nat) : blocked vs ↔ ¬ ∃ v ∈ vs, eligible vs.sum v := by
  unfold blocked eligible
  constructor
  · rintro h ⟨v, hv, he⟩; have := h v hv; omega
  · intro h v hv; exact Nat.lt_of_not_le (fun he => h ⟨v, hv, he⟩)

/-- P 6 full seats ⌊v / (T/S)⌋ = ⌊v*S / T⌋: none for a blocked poll, so all 150 seats are restzetels -/
theorem no_full_seat (vs : List Nat) (h : blocked vs) : ∀ v ∈ vs, v * S / vs.sum = 0 :=
  fun v hv => Nat.div_eq_of_lt (h v hv)

theorem sum_bound (T : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, v * S < T) → vs.sum * S + vs.length ≤ vs.length * T
  | [], _ => by simp
  | a :: l, h => by
    have ha : a * S < T := h a (by simp)
    have ih := sum_bound T l (fun v hv => h v (by simp [hv]))
    simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.succ_mul]
    omega

/-- whole domain: a poll with any valid vote in which no list reaches the kiesdeler needs more than 150 lists -/
theorem needs_more_lists (vs : List Nat) (hT : 0 < vs.sum) (h : blocked vs) : S < vs.length := by
  have hb := sum_bound vs.sum vs h
  have hlen : 0 < vs.length := by
    cases vs with
    | nil => simp at hT
    | cons a l => simp
  have hc : vs.sum * S = S * vs.sum := Nat.mul_comm _ _
  by_cases hn : S < vs.length
  · exact hn
  · have : vs.length * vs.sum ≤ S * vs.sum := Nat.mul_le_mul_right _ (by omega)
    omega

theorem sum_rep (n c : Nat) : (List.replicate n c).sum = n * c := by
  induction n with
  | zero => simp
  | succ k ih => rw [List.replicate_succ, List.sum_cons, ih, Nat.succ_mul, Nat.add_comm]

/-- ... and every number of lists above 150 can do it: n equal lists of c > 0 votes are blocked iff n > 150 -/
theorem equal_poll_blocked_iff (n c : Nat) (hn : 0 < n) (hc : 0 < c) :
    blocked (List.replicate n c) ↔ S < n := by
  unfold blocked
  rw [sum_rep]
  constructor
  · intro h
    have h1 : c * S < n * c := h c (List.mem_replicate.2 ⟨by omega, rfl⟩)
    rw [Nat.mul_comm n c] at h1
    exact Nat.lt_of_mul_lt_mul_left h1
  · intro h v hv
    rw [(List.mem_replicate.1 hv).2, Nat.mul_comm n c]
    exact Nat.mul_lt_mul_of_pos_left h hc

/-- the original poll, now one instance -/
theorem original : blocked (List.replicate 151 150) := (equal_poll_blocked_iff 151 150 (by decide) (by decide)).2 (by decide)

/-- minimal pairs -/
theorem pair_150_lists_of_151 : ¬ blocked (List.replicate 150 151) := fun h =>
  absurd ((equal_poll_blocked_iff 150 151 (by decide) (by decide)).1 h) (by decide)
/-- one list raised to 151 (T = 22651, kiesdeler 151.0067): still every list below -/
theorem pair_one_list_151 : blocked (151 :: List.replicate 150 150) := by
  unfold blocked
  rw [List.sum_cons, sum_rep]
  intro v hv
  rcases List.mem_cons.1 hv with h | h
  · subst h; unfold S; omega
  · rw [(List.mem_replicate.1 h).2]; unfold S; omega
/-- raised to 152 (T = 22652): 152 * 150 = 22800 ≥ 22652, eligible -/
theorem pair_one_list_152 : ¬ blocked (152 :: List.replicate 150 150) := by
  intro h
  have h1 := h 152 (by simp)
  rw [List.sum_cons, sum_rep] at h1
  unfold S at h1; omega

/-- the original spec's floor division (quota := total / seats) -/
def floorEligible (T v : Nat) : Prop := T / S ≤ v
instance (T v : Nat) : Decidable (floorEligible T v) := by unfold floorEligible; infer_instance
instance (T v : Nat) : Decidable (eligible T v) := by unfold eligible; infer_instance
/-- glue bug: at T = 22651 (one list of 151, 150 of 150) the floor spec admits the 151-vote list, the law does not -/
theorem floor_spec_wrong : floorEligible 22651 151 ∧ ¬ eligible 22651 151 := by decide
/-- P 6 with a floor-rounded kiesdeler overstates seats: kiesdeler 150.5 (T = 22575), stemcijfer 300 -/
theorem floor_spec_wrong_P6 : 300 / (22575 / S) = 2 ∧ 300 * S / 22575 = 1 := by decide
/-- the two specs agree whenever the kiesdeler is a whole number (the original's instance) -/
theorem floor_agrees_exact (T v : Nat) (h : T % S = 0) : floorEligible T v ↔ eligible T v := by
  unfold floorEligible eligible
  have hT : T = S * (T / S) := (Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)).symm
  constructor
  · intro hl
    have : S * (T / S) ≤ S * v := Nat.mul_le_mul_left S hl
    rw [Nat.mul_comm S v] at this; omega
  · intro hl
    rw [hT, Nat.mul_comm v S] at hl
    exact Nat.le_of_mul_le_mul_left hl (by decide)

#print axioms blocked_iff_none_eligible
#print axioms needs_more_lists
#print axioms equal_poll_blocked_iff
#print axioms original
#print axioms pair_one_list_151
#print axioms pair_one_list_152
#print axioms floor_spec_wrong
#print axioms floor_agrees_exact
end Improver11
