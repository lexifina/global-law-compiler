import Std

/-! A question about one number, asked at a list of sample points, is answered for every number. Several files of
`formal/z3/wave` ask at each printed limit and at its neighbours (`H1` to `H8`, `E1`, `E2`, `T4case`, `Tdecl`, `roll`): the
points below are among theirs, so their answers hold for all values. What the numbers stand for, and whether a law says so,
is not stated here. glc-prov: method -/

namespace Samples

/-- `P` looks at the value only through the comparisons with the limits `C`. -/
def Sees {α : Type} [LE α] (C : List α) (P : α → Prop) : Prop :=
  ∀ u v, (∀ c ∈ C, (c ≤ u ↔ c ≤ v) ∧ (u ≤ c ↔ v ≤ c)) → (P u ↔ P v)

/-- Whole numbers: every limit, the number before it and the number after it. `0` serves the empty list. -/
def points (C : List Int) : List Int := 0 :: (C ++ C.map (· - 1) ++ C.map (· + 1))

private theorem top (v : Int) : ∀ C : List Int, (∀ c ∈ C, v < c) ∨ ∃ m ∈ C, m ≤ v ∧ ∀ c ∈ C, c ≤ v → c ≤ m
  | [] => .inl (by simp)
  | a :: C => by
    rcases top v C with h | ⟨m, hm, hv, h⟩
    · by_cases k : a ≤ v
      · refine .inr ⟨a, by simp, k, fun c hc l => ?_⟩
        rcases List.mem_cons.1 hc with rfl | hc
        · omega
        · have := h c hc; omega
      · exact .inl fun c hc => by
          rcases List.mem_cons.1 hc with rfl | hc
          · omega
          · exact h c hc
    · by_cases k : a ≤ v ∧ m < a
      · refine .inr ⟨a, by simp, k.1, fun c hc l => ?_⟩
        rcases List.mem_cons.1 hc with rfl | hc
        · omega
        · have := h c hc l; omega
      · refine .inr ⟨m, by simp [hm], hv, fun c hc l => ?_⟩
        rcases List.mem_cons.1 hc with rfl | hc
        · omega
        · exact h c hc l

private theorem low : ∀ C : List Int, C = [] ∨ ∃ m ∈ C, ∀ c ∈ C, m ≤ c
  | [] => .inl rfl
  | a :: C => by
    right
    rcases low C with rfl | ⟨m, hm, h⟩
    · exact ⟨a, by simp, by simp⟩
    · by_cases k : a ≤ m
      · exact ⟨a, by simp, fun c hc => by
          rcases List.mem_cons.1 hc with rfl | hc
          · omega
          · have := h c hc; omega⟩
      · exact ⟨m, by simp [hm], fun c hc => by
          rcases List.mem_cons.1 hc with rfl | hc
          · omega
          · exact h c hc⟩

/-- Every whole number stands to all the limits as one of the points does. -/
theorem stands (C : List Int) (v : Int) : ∃ s ∈ points C, ∀ c ∈ C, (c ≤ v ↔ c ≤ s) ∧ (v ≤ c ↔ s ≤ c) := by
  rcases top v C with h | ⟨m, hm, hv, h⟩
  · rcases low C with rfl | ⟨m, hm, l⟩
    · exact ⟨0, by simp [points], by simp⟩
    · refine ⟨m - 1, by simp only [points, List.mem_cons, List.mem_append, List.mem_map]; exact .inr (.inl (.inr ⟨m, hm, rfl⟩)), fun c hc => ?_⟩
      have := h c hc; have := l c hc; omega
  · by_cases e : v = m
    · exact ⟨m, by simp [points, hm], fun c _ => by omega⟩
    · refine ⟨m + 1, by simp only [points, List.mem_cons, List.mem_append, List.mem_map]; exact .inr (.inr ⟨m, hm, rfl⟩), fun c hc => ?_⟩
      have := h c hc; omega

/-- Asking at the points is asking about every whole number. -/
theorem decides (C : List Int) (P : Int → Prop) (h : Sees C P) : (∃ v, P v) ↔ ∃ s ∈ points C, P s :=
  ⟨fun ⟨v, p⟩ => let ⟨s, m, e⟩ := stands C v; ⟨s, m, (h v s e).1 p⟩, fun ⟨s, _, p⟩ => ⟨s, p⟩⟩

theorem decides_all (C : List Int) (P : Int → Prop) (h : Sees C P) : (∀ v, P v) ↔ ∀ s ∈ points C, P s :=
  ⟨fun p s _ => p s, fun p v => let ⟨s, m, e⟩ := stands C v; (h v s e).2 (p s m)⟩

/-- The neighbours are needed: at the limit alone the question "more than 5" is missed. -/
theorem neighbours_needed : ∃ (C : List Int) (P : Int → Prop), Sees C P ∧ (∃ v, P v) ∧ ¬ ∃ s ∈ C, P s :=
  ⟨[5], fun v => ¬ v ≤ 5, fun u v h => not_congr (h 5 (by simp)).2, ⟨6, by decide⟩, by simp⟩

/-- So is the condition on `P`: "exactly 9" is missed by the points of the limit 5. -/
theorem sees_needed : ∃ (C : List Int) (P : Int → Prop), (∃ v, P v) ∧ ¬ ∃ s ∈ points C, P s :=
  ⟨[5], fun v => v = 9, ⟨9, rfl⟩, by decide⟩

/-- Fractions (`H3`, `H6`): one class up to `p`, the next from `q`. Both hold exactly on the stretch from `q` to `p`. -/
theorem both (p q : Rat) : (∃ v, v ≤ p ∧ q ≤ v) ↔ q ≤ p :=
  ⟨fun ⟨v, a, b⟩ => by grind, fun h => ⟨p, by grind⟩⟩
theorem both_only (p v : Rat) : v ≤ p ∧ p ≤ v ↔ v = p := by grind

/-- Neither below `p` nor above `q`: exactly the stretch from `p` to `q`, and one value when they are equal. -/
theorem neither (p q : Rat) : (∃ v, ¬ v < p ∧ ¬ q < v) ↔ p ≤ q :=
  ⟨fun ⟨v, a, b⟩ => by grind, fun h => ⟨p, by grind⟩⟩
theorem neither_only (p v : Rat) : ¬ v < p ∧ ¬ p < v ↔ v = p := by grind

/-- Two classes written in whole numbers, up to `p` and from `q`, leave the numbers strictly between them (`H5`, `H7`,
`H8`, `roll`). -/
theorem between (a p q b v : Int) (h : a ≤ v ∧ v ≤ b) :
    ¬ (a ≤ v ∧ v ≤ p) ∧ ¬ (q ≤ v ∧ v ≤ b) ↔ p < v ∧ v < q := by omega

/- The files' numbers. `H1`: both an adult from 18 and a juvenile under 20, at 18 and 19 only. -/
example (v : Int) : 18 ≤ v ∧ v < 20 ↔ v = 18 ∨ v = 19 := by omega
/- `H2`: from 50,000 to the printed 10 there is no amount; with ten million there is. -/
example : ¬ ∃ v : Int, 50000 ≤ v ∧ v ≤ 10 := by omega
example : ∃ v : Int, 50000 ≤ v ∧ v ≤ 10000000 := ⟨50000, by decide⟩
/- `H4`: more than 400 and not more than 600. -/
example (v : Int) : 400 < v ∧ ¬ 600 < v ↔ 401 ≤ v ∧ v ≤ 600 := by omega
/- `H5`, `roll`: below 5,000 and from 5,001 miss only 5,000. `H7`: only 1,000. `H8` in whole euros: none; its cents are `Windows.gap`. -/
example (v : Int) : ¬ v < 5000 ∧ ¬ 5001 ≤ v ↔ v = 5000 := by omega
example (v : Int) : ¬ v < 1000 ∧ ¬ 1001 ≤ v ↔ v = 1000 := by omega
example : ¬ ∃ v : Int, ¬ v ≤ 25000 ∧ ¬ 25001 ≤ v := by omega
/- `E1`, `E2`: a loss counted without a threshold and not above 500. -/
example (v : Int) : 0 < v ∧ ¬ 500 < v ↔ 1 ≤ v ∧ v ≤ 500 := by omega
/- `T4case`: the ages that only the earlier minimum admits, 14 then 16 and 15 then 16. `Tdecl`: equal minimums, none. -/
example (v : Int) : 14 ≤ v ∧ ¬ 16 ≤ v ↔ v = 14 ∨ v = 15 := by omega
example (v : Int) : 15 ≤ v ∧ ¬ 16 ≤ v ↔ v = 15 := by omega
example (m : Int) : ¬ ∃ v : Int, m ≤ v ∧ ¬ m ≤ v := by omega

end Samples
