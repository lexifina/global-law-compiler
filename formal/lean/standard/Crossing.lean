import Coverage
namespace Packed

def flip (m : List Bool) := m.map (!·)

theorem subtract (m : List Bool) (ws : List Nat) (h : m.length = ws.length) :
    value (flip m) ws + value m ws = ws.sum := by
  induction m generalizing ws with
  | nil => cases ws <;> simp [flip, value] at *
  | cons b bs ih =>
    cases ws with
    | nil => simp at h
    | cons w ws =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      have := ih ws h
      cases b <;> simp [flip, value] at * <;> omega

variable {n u s rv rt : Nat} {ps : List Nat} {v t : Column}

def cross (c : Column) (l r : List Bool) := c.cut ≤ value l c.left + value r c.right

theorem relative (a : v.room) (l r : List Bool) (h : r.length = v.right.length) :
    (score v false (flip r) ≤ score v true l ↔ cross v l r) ∧
    (score v true l ≤ score v false (flip r) ↔ ¬ cross v l r) := by
  have h' := subtract r v.right h
  unfold Column.room at a
  simp [score, cross]
  omega

theorem agree (unit : Contains n u (fun _ => 1)) (a : v.room) (b : t.room)
    (size : n = 2^(ps.length+1)) (pass : chain n u (columnPack u s ps v) rv 1)
    (tick : chain n u (columnPack u s ps t) rt 0) (l r : List Bool)
    (len : l.length = ps.length) (right : r.length = ps.length)
    (hv : r.length = v.right.length) (ht : r.length = t.right.length) :
    cross v l r ↔ cross t l r := by
  have ord := monotone unit a (by decide) pass
  have weak := monotone unit b (by decide) tick
  obtain ⟨i,hi,is,im⟩ := seen ord size true l len
  obtain ⟨j,hj,js,jm⟩ := seen ord size false (flip r) (by simp [flip, right])
  have lhs := relative a l r hv
  have rhs := relative b l r ht
  rcases Nat.lt_trichotomy i j with lt|eq|gt
  · have av := ord i j lt hj
    have at' := weak i j lt hj
    simp only [key, is, im, js, jm] at av at'
    exact iff_of_false (lhs.2.mp (by omega)) (rhs.2.mp (by omega))
  · simp [eq, js] at is
  · have av := ord j i gt hi
    have at' := weak j i gt hi
    simp only [key, is, im, js, jm] at av at'
    exact iff_of_true (lhs.1.mp (by omega)) (rhs.1.mp (by omega))
end Packed
