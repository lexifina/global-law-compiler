/-
WllLemmas.Sums: general lemmas for faults the text itself fixes arithmetically (RDLN-D, 19 Dec 2026):
a stated total that is not the sum of the listed parts; shares that must make a whole and do not;
a stated number of members/items that is not the number listed; a range whose bounds are reversed.
Each case file states the quoted numbers and closes the goal with one of these lemmas plus `decide`.
Standard axioms only, no sorry. Import with `import WllLemmas.Sums`. Used by: RDLN-D (verify-sums).
-/
namespace WllLemmas.Sums

/-- The check a case file runs: the listed parts `ps` add up to the stated total `T`. -/
def sumConsistent (T : Nat) (ps : List Nat) : Bool := ps.sum == T

/-- A stated total `T` differs from the sum of the listed parts `ps` (closed by `decide` on the check). -/
theorem total_ne_sum (T : Nat) (ps : List Nat) (h : sumConsistent T ps = false) : ps.sum ≠ T := by
  intro e; simp [sumConsistent, e] at h

/-- Mutation guard: had the stated total been the sum, the check would pass, so the stated
total is the decisive number of every `total_ne_sum` instance. -/
theorem consistent_at_sum (ps : List Nat) : sumConsistent ps.sum ps = true := by
  simp [sumConsistent]

/-- Signed gap between the stated total and the sum of the parts (what a case reports). -/
def gap (T : Nat) (ps : List Nat) : Int := (T : Int) - (ps.sum : Int)

theorem gap_ne_zero (T : Nat) (ps : List Nat) (h : sumConsistent T ps = false) : gap T ps ≠ 0 := by
  have := total_ne_sum T ps h; unfold gap; omega

/-- Count form: a stated number `n` of members/items differs from the number of listed items,
each listed item carrying its own stated multiplicity (1 for "the director", 2 for "two members of ..."). -/
theorem count_ne_listed (n : Nat) (mult : List Nat) (h : sumConsistent n mult = false) :
    mult.sum ≠ n := total_ne_sum n mult h

/-- Plain list form: `n` stated, `items` listed one each. -/
theorem count_ne_length {α : Type} (n : Nat) (items : List α) (h : (items.length == n) = false) :
    items.length ≠ n := by intro e; simp [e] at h

/-- Lower-bound reading: if each listed part is only a minimum ("at least p_i"), the actual parts
are `p_i + e_i` for some extras `e_i`; they still exceed a stated total below the sum of the minimums. -/
theorem overflow_of_minimums (T : Nat) (ps extras : List Nat) (hlen : extras.length = ps.length)
    (hT : T < ps.sum) : (List.zipWith (· + ·) ps extras).sum ≠ T := by
  have key : ∀ (xs es : List Nat), es.length = xs.length → xs.sum ≤ (List.zipWith (· + ·) xs es).sum := by
    intro xs
    induction xs with
    | nil => intro es _; simp
    | cons x xs ih =>
      intro es h
      cases es with
      | nil => simp at h
      | cons e es =>
        simp only [List.zipWith_cons_cons, List.sum_cons]
        have := ih es (by simpa using h)
        omega
  have := key ps extras hlen
  omega

/-- Shares form (scaled to integers, e.g. hundredths of a percent): listed shares that must make
the whole `W` (100 or 10000) do not. -/
theorem shares_ne_whole (W : Nat) (shares : List Nat) (h : sumConsistent W shares = false) :
    shares.sum ≠ W := total_ne_sum W shares h

/-- Reversed range: a range "from lo to hi" with hi < lo contains no value. -/
theorem range_empty_of_reversed (lo hi : Nat) (h : hi < lo) : ∀ x : Nat, ¬ (lo ≤ x ∧ x ≤ hi) := by
  intro x ⟨h1, h2⟩; omega

end WllLemmas.Sums
