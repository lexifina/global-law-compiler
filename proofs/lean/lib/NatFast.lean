import NatCore
/-! Fast witness for long sequences that turn back: `Juris.dupTest` is quadratic in the kernel (a 2,284-unit
Italian sequence did not finish in 3 minutes), so a repeated number is shown by a linear count instead. Proved once. -/
namespace National

theorem count_le_one_of_nodup : ∀ (xs : List Int) (a : Int), xs.Nodup → xs.count a ≤ 1
  | [], _, _ => by simp
  | x :: xs, a, h => by
    rw [List.nodup_cons] at h
    by_cases hx : x = a
    · subst hx
      have h0 : xs.count x = 0 := List.count_eq_zero.mpr h.1
      simp [h0]
    · have ih := count_le_one_of_nodup xs a h.2
      have hb : (x == a) = false := by simp [hx]
      rw [List.count_cons, hb]
      simpa using ih

/-- A number counted twice makes the sequence not clean (`bad` is true), by `bad_iff`. -/
theorem bad_of_count (xs : List Int) (a : Int) (h : 2 ≤ xs.count a) : bad xs = true := by
  rw [bad_iff]
  intro hc
  have := count_le_one_of_nodup xs a hc.1
  omega

theorem filter_single_of_count (xs : List Int) (a : Int) (h : 2 ≤ xs.count a) : [xs].filter bad = [xs] := by
  simp [bad_of_count xs a h]

end National
