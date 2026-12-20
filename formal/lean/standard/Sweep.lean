import Balance

/- Ordered frontier search. Columns are (source quantity, target quantity). -/
namespace Calibrate
abbrev Pair := Int × Int

def obey (t a b : Pair) := t.1 ≤ a.1+b.1 → t.2 ≤ a.2+b.2

def Everywhere (t : Pair) (l r : List Pair) : Prop := ∀ a ∈ l, ∀ b ∈ r, obey t a b

def byTarget (a b : Pair) := decide (a.2 ≤ b.2)
def bySource (a b : Pair) := decide (b.1 ≤ a.1)

-- No unproved fuel assumption in the public checker. Exhaustion fails closed.
def scan (t : Pair) : Nat → List Pair → List Pair → Bool
  | _, [], _ => true
  | _, _, [] => true
  | 0, _, _ => false
  | n+1, a::l, b::r =>
    if a.1+b.1 < t.1 then scan t n l (b::r)
    else if t.2 ≤ a.2+b.2 then scan t n (a::l) r
    else false

private theorem discardLeft {t a b : Pair} {l r : List Pair}
    (h : ∀ y ∈ r, bySource b y) (lo : a.1+b.1 < t.1) :
    Everywhere t (a::l) (b::r) ↔ Everywhere t l (b::r) := by
  constructor
  · intro all x hx
    exact all x (List.mem_cons_of_mem _ hx)
  · intro rest x hx y hy
    rcases List.mem_cons.mp hx with rfl|hx
    · have small : y.1 ≤ b.1 := by
        rcases List.mem_cons.mp hy with rfl|hy
        · exact Int.le_refl _
        · exact of_decide_eq_true (h y hy)
      unfold obey
      omega
    · exact rest x hx y hy

private theorem discardRight {t a b : Pair} {l r : List Pair}
    (h : ∀ x ∈ l, byTarget a x) (hi : t.2 ≤ a.2+b.2) :
    Everywhere t (a::l) (b::r) ↔ Everywhere t (a::l) r := by
  constructor
  · intro all x hx y hy
    exact all x hx y (List.mem_cons_of_mem _ hy)
  · intro rest x hx y hy
    rcases List.mem_cons.mp hy with rfl|hy
    · have big : a.2 ≤ x.2 := by
        rcases List.mem_cons.mp hx with rfl|hx
        · exact Int.le_refl _
        · exact of_decide_eq_true (h x hx)
      unfold obey
      omega
    · exact rest x hx y hy

private theorem scan_iff (t : Pair) (l r : List Pair) (n : Nat)
    (hl : List.Pairwise (fun a b => byTarget a b = true) l)
    (hr : List.Pairwise (fun a b => bySource a b = true) r)
    (hn : l.length+r.length ≤ n) :
    scan t n l r ↔ Everywhere t l r := by
  induction n generalizing l r with
  | zero =>
    cases l <;> simp_all [scan, Everywhere]
  | succ n ih =>
    cases l with
    | nil => simp [scan, Everywhere]
    | cons a l =>
      cases r with
      | nil => simp [scan, Everywhere]
      | cons b r =>
        have pl := List.pairwise_cons.mp hl
        have pr := List.pairwise_cons.mp hr
        simp only [List.length_cons] at hn
        rw [scan]
        split
        next lo =>
          rw [discardLeft pr.1 lo]
          exact ih _ _ pl.2 hr (by simp; omega)
        next ge =>
          split
          next hi =>
            rw [discardRight pl.1 hi]
            exact ih _ _ hl pr.2 (by simp; omega)
          next lt =>
            have counter : ¬ Everywhere t (a::l) (b::r) := by
              intro ok
              exact lt (ok a (by simp) b (by simp) (Int.not_lt.mp ge))
            simp [counter]

def checkOrder (t : Pair) (l r : List Pair) : Bool :=
  scan t (l.length+r.length) (l.mergeSort byTarget) (r.mergeSort bySource)

theorem checkOrder_iff (t : Pair) (l r : List Pair) :
    checkOrder t l r ↔ Everywhere t l r := by
  have hl : List.Pairwise (fun a b => byTarget a b = true) (l.mergeSort byTarget) :=
    List.pairwise_mergeSort (by simp [byTarget]; intros; omega)
      (by simp [byTarget]; intros; omega) _
  have hr : List.Pairwise (fun a b => bySource a b = true) (r.mergeSort bySource) :=
    List.pairwise_mergeSort (by simp [bySource]; intros; omega)
      (by simp [bySource]; intros; omega) _
  unfold checkOrder
  rw [scan_iff t _ _ _ hl hr (by simp)]
  simp only [Everywhere, List.mem_mergeSort]

def compareCuts (t : Pair) (l r : List Pair) :=
  checkOrder t l r && checkOrder t.swap (l.map Prod.swap) (r.map Prod.swap)

theorem compareCuts_iff (t : Pair) (l r : List Pair) :
    compareCuts t l r ↔ ∀ a ∈ l, ∀ b ∈ r, (t.1 ≤ a.1+b.1 ↔ t.2 ≤ a.2+b.2) := by
  simp only [compareCuts, Bool.and_eq_true, checkOrder_iff]
  constructor
  · rintro ⟨f,r'⟩ a ha b hb
    exact ⟨f a ha b hb, r' _ (List.mem_map_of_mem ha) _ (List.mem_map_of_mem hb)⟩
  · intro h
    refine ⟨fun a ha b hb => (h a ha b hb).mp, ?_⟩
    intro a ha b hb
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp ha
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp hb
    exact (h x hx y hy).mpr

-- Sums of all partial masks, not the partial masks themselves.
def pairs : List Int → List Int → List Pair
  | v::vs, y::ys =>
    let tail := pairs vs ys
    tail ++ tail.map (fun p => (v+p.1, y+p.2))
  | _, _ => [(0,0)]

theorem mem_pairs (w x : List Int) (len : x.length = w.length) (p : Pair) :
    p ∈ pairs w x ↔ ∃ m : Mask, m.length = w.length ∧ p = (selected m w, selected m x) := by
  induction w generalizing x p with
  | nil =>
    cases x with
    | nil => simp [pairs, selected]
    | cons y ys => simp at len
  | cons v vs ih =>
    cases x with
    | nil => simp at len
    | cons y ys =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      simp only [pairs, List.mem_append, List.mem_map, ih ys len]
      constructor
      · rintro (⟨m,hl,rfl⟩ | ⟨_,⟨m,hl,rfl⟩,rfl⟩)
        · exact ⟨false::m, by simp [hl], by simp [selected]⟩
        · exact ⟨true::m, by simp [hl], by simp [selected]⟩
      · rintro ⟨m,hl,rfl⟩
        cases m with
        | nil => simp at hl
        | cons b bs =>
          simp only [List.length_cons, Nat.succ.injEq] at hl
          cases b
          · exact Or.inl ⟨bs,hl,by simp [selected]⟩
          · exact Or.inr ⟨_,⟨bs,hl,rfl⟩,by simp [selected]⟩

theorem appendSelected (a b : Mask) (u v : List Int) (len : a.length = u.length) :
    selected (a++b) (u++v) = selected a u + selected b v := by
  induction a generalizing u with
  | nil => cases u <;> simp_all [selected]
  | cons bit bs ih =>
    cases u with
    | nil => simp at len
    | cons w ws =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      simp [selected, ih ws len, Int.add_assoc]

theorem splitSelected (m : Mask) (w : List Int) (len : m.length = w.length) (i : Nat) :
    selected m w = selected (m.take i) (w.take i) + selected (m.drop i) (w.drop i) := by
  have e := appendSelected (m.take i) (m.drop i) (w.take i) (w.drop i) (by simp [len])
  rw [List.take_append_drop, List.take_append_drop] at e
  exact e

theorem allPairs (w x : List Int) (len : x.length = w.length) (t : Pair) (i : Nat) :
    compareCuts t (pairs (w.take i) (x.take i)) (pairs (w.drop i) (x.drop i)) ↔
    ∀ m : Mask, m.length = w.length → (t.1 ≤ selected m w ↔ t.2 ≤ selected m x) := by
  rw [compareCuts_iff]
  simp only [mem_pairs (w.take i) (x.take i) (by simp [len]),
    mem_pairs (w.drop i) (x.drop i) (by simp [len])]
  constructor
  · intro all m hm
    rw [splitSelected m w hm i, splitSelected m x (hm.trans len.symm) i]
    exact all _ ⟨m.take i,by simp [hm],rfl⟩ _ ⟨m.drop i,by simp [hm],rfl⟩
  · rintro h _ ⟨a,ha,rfl⟩ _ ⟨b,hb,rfl⟩
    have ab := h (a++b) (by rw [List.length_append, ha, hb, ← List.length_append,
        List.take_append_drop])
    have hw := appendSelected a b (w.take i) (w.drop i) ha
    have hx := appendSelected a b (x.take i) (x.drop i) (by simp [ha,len])
    rw [List.take_append_drop] at hw hx
    rw [hw, hx] at ab
    exact ab

def checkPrimal (w : List Int) (cuts : List Cut) (s : Int) (x : List Int) (i : Nat) : Bool :=
  decide (x.length = w.length ∧ x.sum = 100*s) &&
    let l := pairs (w.take i) (x.take i)
    let r := pairs (w.drop i) (x.drop i)
    cuts.all (fun c => compareCuts (c.1,c.2*s) l r)

theorem checkPrimal_iff (w : List Int) (cuts : List Cut) (s : Int) (x : List Int) (i : Nat) :
    checkPrimal w cuts s x i ↔ Fits w cuts s x := by
  by_cases len : x.length = w.length
  · simp only [checkPrimal, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
      allPairs w x len, Fits, and_assoc]
  · simp [checkPrimal, Fits, len]

end Calibrate
#print axioms Calibrate.checkPrimal_iff
