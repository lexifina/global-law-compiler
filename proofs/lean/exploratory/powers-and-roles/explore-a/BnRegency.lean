-- proof-id: pf-9fcf48143951
import Cases.BruneiRegency
/-! Brunei, Succession and Regency Proclamation 1959 ss.11, 13, 14, 29 and Constitution art 7(1), in the 2021 and 2024 texts:
who can convene the body before which a Regent must swear after a Sultan under 18 accedes. The model and the proofs are in
`proofs/lean/lib/Cases/BruneiRegency.lean`; this file states the results. -/
open Cases.BruneiRegency
theorem minor_needs_no_s32 (d : Demise) (h : heirAdult d = false) :
    ¬ (d.s32Alive = true ∧ d.s32Adult = true) ∧ s32AdultAfter d = false := by
  first | exact Cases.BruneiRegency.minor_needs_no_s32 | (apply Cases.BruneiRegency.minor_needs_no_s32 <;> assumption)

theorem lock21_step {s s'} (h : lock21 s) (st : Step .t2021 s s') : lock21 s' := by
  first | exact Cases.BruneiRegency.lock21_step | (apply Cases.BruneiRegency.lock21_step <;> assumption)

/-- Theorem 1 (2021 text): after any minor's accession, no sequence of lawful acts ever
    produces a performer of the State functions (until the Sultan comes of age). -/
theorem lock2021 {s s'} (h0 : minorStart s) (r : Reach .t2021 s s') : performer s' = false := by
  first | exact Cases.BruneiRegency.lock2021 | (apply Cases.BruneiRegency.lock2021 <;> assumption)

/-- Theorem 2 (2024 text, open case): with a CoS President or Vice-President in office,
    a sworn Regent is reached in two lawful acts. -/
theorem open2024 {s} (_h0 : minorStart s) (hh : s.cosHead = true) :
    ∃ s', Reach .t2024 s s' ∧ performer s' = true := by
  first | exact Cases.BruneiRegency.open2024 | (apply Cases.BruneiRegency.open2024 <;> assumption)

theorem lock24_step {s s'} (h : lock24 s) (st : Step .t2024 s s') : lock24 s' := by
  first | exact Cases.BruneiRegency.lock24_step | (apply Cases.BruneiRegency.lock24_step <;> assumption)

theorem residual2024 {s s'} (h0 : minorStart s) (hh : s.cosHead = false)
    (r : Reach .t2024 s s') : performer s' = false := by
  first | exact Cases.BruneiRegency.residual2024 | (apply Cases.BruneiRegency.residual2024 <;> assumption)

theorem mutation_lenient : ∃ s, lock21 s ∧ canSummonLenient s = true := by
  first | exact Cases.BruneiRegency.mutation_lenient | (apply Cases.BruneiRegency.mutation_lenient <;> assumption)

/-- Exact (2024 text): after a minor's accession someone can come to perform the State functions iff the Council of
Succession has a President or Vice-President. -/
theorem reach2024_iff {s} (h0 : minorStart s) :
    (∃ s', Reach .t2024 s s' ∧ performer s' = true) ↔ s.cosHead = true := by
  first | exact Cases.BruneiRegency.reach2024_iff | (apply Cases.BruneiRegency.reach2024_iff <;> assumption)

/-- The starting state occurs, with and without the officers. -/
theorem minorStart_witness (c : Bool) : minorStart ⟨false,false,false,false,false,c,false⟩ := by
  first | exact Cases.BruneiRegency.minorStart_witness | (apply Cases.BruneiRegency.minorStart_witness <;> assumption)

#print axioms minor_needs_no_s32
#print axioms lock21_step
#print axioms lock2021
#print axioms open2024
#print axioms lock24_step
#print axioms residual2024
#print axioms mutation_lenient
#print axioms reach2024_iff
#print axioms minorStart_witness
