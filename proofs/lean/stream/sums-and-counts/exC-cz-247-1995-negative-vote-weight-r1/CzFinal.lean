-- proof-id: pf-5115574727e7
import CzModel
import Chunk_true_0
import Chunk_false_0
import Chunk_true_1
import Chunk_false_1
import Chunk_true_2
import Chunk_false_2
import Chunk_true_3
import Chunk_false_3
import Chunk_true_4
import Chunk_false_4
import Chunk_true_5
import Chunk_false_5
import Chunk_true_6
import Chunk_false_6
import Chunk_true_7
import Chunk_false_7
import Chunk_true_8
import Chunk_false_8
import Chunk_true_9
import Chunk_false_9
import Chunk_true_10
import Chunk_false_10
import Chunk_true_11
import Chunk_false_11
import Chunk_true_12
import Chunk_false_12
import Chunk_true_13
import Chunk_false_13
import Chunk_true_14
import Chunk_false_14
import Chunk_true_15
import Chunk_false_15
import Chunk_true_16
import Chunk_false_16
import Chunk_true_17
import Chunk_false_17
import Chunk_true_18
import Chunk_false_18
import Chunk_true_19
import Chunk_false_19
import Chunk_true_20
import Chunk_false_20
import Chunk_true_21
import Chunk_false_21
import Chunk_true_22
import Chunk_false_22
import Chunk_true_23
import Chunk_false_23
import Chunk_true_24
import Chunk_false_24
import Chunk_true_25
import Chunk_false_25
import Chunk_true_26
import Chunk_false_26
import Chunk_true_27
import Chunk_false_27
import Chunk_true_28
import Chunk_false_28
import Chunk_true_29
import Chunk_false_29
import Chunk_true_30
import Chunk_false_30
import Chunk_true_31
import Chunk_false_31
import Chunk_true_32
import Chunk_false_32
import Chunk_true_33
import Chunk_false_33
import Chunk_true_34
import Chunk_false_34
import Chunk_true_35
import Chunk_false_35
import Chunk_true_36
import Chunk_false_36
import Chunk_true_37
import Chunk_false_37
import Chunk_true_38
import Chunk_false_38
import Chunk_true_39
import Chunk_false_39
import Chunk_true_40
import Chunk_false_40
import Chunk_true_41
import Chunk_false_41
import Chunk_true_42
import Chunk_false_42
import Chunk_true_43
import Chunk_false_43

attribute [local irreducible] allIn

theorem allIn_full (rd : Bool) (h : ∀ i, i < 43 → allIn rd (100 * i) 100 = true) (h43 : allIn rd 4300 7 = true) :
    allIn rd 0 4307 = true := by
  have step : ∀ m, m ≤ 43 → allIn rd 0 (100 * m) = true := by
    intro m
    induction m with
    | zero => intro _; exact (by unfold allIn; rfl : allIn rd 0 0 = true)
    | succ m ih =>
      intro hm
      have e : 100 * (m + 1) = 0 + 100 * m + 100 := by rw [Nat.zero_add, Nat.mul_succ]
      have h1 := ih (Nat.le_of_succ_le hm)
      have h2 := h m (Nat.lt_of_succ_le hm)
      have h3 := allIn_add rd 0 (100 * m) 100
      rw [Nat.zero_add] at h3
      rw [e, Nat.zero_add, h3, h1, h2]; rfl
  have h4 := allIn_add rd 0 (100 * 43) 7
  rw [Nat.zero_add, step 43 (Nat.le_refl _), h43] at h4
  exact h4

theorem chunks_true : ∀ i, i < 43 → allIn true (100 * i) 100 = true := by
  intro i hi
  match i, hi with
  | 0, _ => exact chunk_true_0
  | 1, _ => exact chunk_true_1
  | 2, _ => exact chunk_true_2
  | 3, _ => exact chunk_true_3
  | 4, _ => exact chunk_true_4
  | 5, _ => exact chunk_true_5
  | 6, _ => exact chunk_true_6
  | 7, _ => exact chunk_true_7
  | 8, _ => exact chunk_true_8
  | 9, _ => exact chunk_true_9
  | 10, _ => exact chunk_true_10
  | 11, _ => exact chunk_true_11
  | 12, _ => exact chunk_true_12
  | 13, _ => exact chunk_true_13
  | 14, _ => exact chunk_true_14
  | 15, _ => exact chunk_true_15
  | 16, _ => exact chunk_true_16
  | 17, _ => exact chunk_true_17
  | 18, _ => exact chunk_true_18
  | 19, _ => exact chunk_true_19
  | 20, _ => exact chunk_true_20
  | 21, _ => exact chunk_true_21
  | 22, _ => exact chunk_true_22
  | 23, _ => exact chunk_true_23
  | 24, _ => exact chunk_true_24
  | 25, _ => exact chunk_true_25
  | 26, _ => exact chunk_true_26
  | 27, _ => exact chunk_true_27
  | 28, _ => exact chunk_true_28
  | 29, _ => exact chunk_true_29
  | 30, _ => exact chunk_true_30
  | 31, _ => exact chunk_true_31
  | 32, _ => exact chunk_true_32
  | 33, _ => exact chunk_true_33
  | 34, _ => exact chunk_true_34
  | 35, _ => exact chunk_true_35
  | 36, _ => exact chunk_true_36
  | 37, _ => exact chunk_true_37
  | 38, _ => exact chunk_true_38
  | 39, _ => exact chunk_true_39
  | 40, _ => exact chunk_true_40
  | 41, _ => exact chunk_true_41
  | 42, _ => exact chunk_true_42
  | n + 43, h => exact absurd h (by omega)

theorem chunks_false : ∀ i, i < 43 → allIn false (100 * i) 100 = true := by
  intro i hi
  match i, hi with
  | 0, _ => exact chunk_false_0
  | 1, _ => exact chunk_false_1
  | 2, _ => exact chunk_false_2
  | 3, _ => exact chunk_false_3
  | 4, _ => exact chunk_false_4
  | 5, _ => exact chunk_false_5
  | 6, _ => exact chunk_false_6
  | 7, _ => exact chunk_false_7
  | 8, _ => exact chunk_false_8
  | 9, _ => exact chunk_false_9
  | 10, _ => exact chunk_false_10
  | 11, _ => exact chunk_false_11
  | 12, _ => exact chunk_false_12
  | 13, _ => exact chunk_false_13
  | 14, _ => exact chunk_false_14
  | 15, _ => exact chunk_false_15
  | 16, _ => exact chunk_false_16
  | 17, _ => exact chunk_false_17
  | 18, _ => exact chunk_false_18
  | 19, _ => exact chunk_false_19
  | 20, _ => exact chunk_false_20
  | 21, _ => exact chunk_false_21
  | 22, _ => exact chunk_false_22
  | 23, _ => exact chunk_false_23
  | 24, _ => exact chunk_false_24
  | 25, _ => exact chunk_false_25
  | 26, _ => exact chunk_false_26
  | 27, _ => exact chunk_false_27
  | 28, _ => exact chunk_false_28
  | 29, _ => exact chunk_false_29
  | 30, _ => exact chunk_false_30
  | 31, _ => exact chunk_false_31
  | 32, _ => exact chunk_false_32
  | 33, _ => exact chunk_false_33
  | 34, _ => exact chunk_false_34
  | 35, _ => exact chunk_false_35
  | 36, _ => exact chunk_false_36
  | 37, _ => exact chunk_false_37
  | 38, _ => exact chunk_false_38
  | 39, _ => exact chunk_false_39
  | 40, _ => exact chunk_false_40
  | 41, _ => exact chunk_false_41
  | 42, _ => exact chunk_false_42
  | n + 43, h => exact absurd h (by omega)

/-- For every d ≤ 4306 (both readings): s.49 gives the same four lists, no lot is needed,
and ANO keeps at least 72 seats. -/
theorem minimal_line : ∀ d, d < 4307 → okAt true d = true ∧ okAt false d = true := by
  intro d hd
  have a := allIn_spec true 0 4307 (allIn_full true chunks_true chunk_true_43) d hd
  have b := allIn_spec false 0 4307 (allIn_full false chunks_false chunk_false_43) d hd
  rw [Nat.zero_add] at a b
  exact ⟨a, b⟩

/-- The official 2021 result (every region, every list) is reproduced under both
readings, every step decided without a lot. -/
theorem official_reproduced :
    (run true 0).perRegion = official2021 ∧ (run false 0).perRegion = official2021 ∧
    (run true 0).totals = [20, 71, 37, 72] ∧ (run true 0).lotFree = true ∧
    (run false 0).lotFree = true ∧ thresholdOk 0 = true := by decide +kernel

/-- 4,308 more ANO votes in Prague: ANO falls from 72 to 71 seats (both readings). -/
theorem more_votes_fewer_seats :
    (run true 4308).totals = [21, 71, 37, 71] ∧ (run true 4308).lotFree = true ∧
    (run false 4308).totals = [20, 72, 37, 71] ∧ (run false 4308).lotFree = true ∧
    thresholdOk 4308 = true := by decide +kernel

/-- The mechanism: s.48 moves a seat from South Bohemia (region 3) to Prague. -/
theorem mechanism :
    (run true 0).regionSeats.take 3 = [23, 26, 13] ∧ (run true 4308).regionSeats.take 3 = [24, 26, 12] ∧
    ((run true 0).first.getD 2 []).getD 3 0 = 5 ∧ ((run true 4308).first.getD 2 []).getD 3 0 = 4 := by
  decide +kernel

/-- At 4,307 the s.48 remainders of Prague and South Bohemia tie: the seat is drawn by lot. -/
theorem lot_at_4307 : lsum (s48 200 (validD 4307)) = 201 := by decide +kernel


#print axioms official_reproduced
#print axioms more_votes_fewer_seats
#print axioms mechanism
#print axioms lot_at_4307
#print axioms minimal_line
