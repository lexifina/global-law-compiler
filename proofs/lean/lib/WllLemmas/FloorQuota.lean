/-!
WllLemmas.FloorQuota. A quota taken as the whole part of votes / seats, and candidates each elected on reaching it.
* `floor_quota_iff` : k candidates with v votes each and w other votes, s seats: v reaches the whole-number quota iff
  k * v + w < (v + 1) * s.
* `one_too_many_iff`: with k = s + 1 candidates (one more than the seats) all reach it iff v + w < s.
The control is the other direction: at v + w ≥ s the extra candidate is not elected.
-/
namespace WllLemmas.FloorQuota

theorem floor_quota_iff (s k v w : Nat) (hs : 0 < s) : (k * v + w) / s ≤ v ↔ k * v + w < (v + 1) * s := by
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hs]

theorem one_too_many_iff (s v w : Nat) (hs : 0 < s) : ((s + 1) * v + w) / s ≤ v ↔ v + w < s := by
  rw [floor_quota_iff s (s + 1) v w hs, Nat.succ_mul, Nat.succ_mul, Nat.mul_comm v s]
  omega

end WllLemmas.FloorQuota
#print axioms WllLemmas.FloorQuota.one_too_many_iff
