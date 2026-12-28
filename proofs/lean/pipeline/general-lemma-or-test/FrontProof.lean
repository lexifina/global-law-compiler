-- proof-id: pf-889d493a1ce8
/- No law is encoded here. Properties F01 ... of the table of best results per budget built from a list of text spans:
the table is ascending, complete, and no other table of the same results is shorter. The statements are in `PacketF`. -/
import MaskProof
import PacketF
namespace RuleSpan

private theorem costLe (f : Fraction) (b c : Nat) : weight f b c ≤ c+1 := by
  cases t : f.sense <;> simp [weight,t] <;> split <;> first | omega | (split <;> omega)

private theorem costIff (f : Fraction) (b c v : Nat) (le : v ≤ c) :
    decide (v < weight f b c) = !f.applies v b := by
  have lt (n : Nat) (p : 0 < f.denominator) :
      (n-1)/f.denominator < v ↔ n-1 < v*f.denominator := Nat.div_lt_iff_lt_mul p
  apply Bool.eq_iff_iff.mpr
  cases t : f.sense <;> simp [weight,Fraction.applies,t]
  · split
    · rename_i z; simp [z];omega
    · have q := lt (b*f.numerator+1) (by omega);simp at q;omega
  · split
    · omega
    · split
      · rename_i z; simp [z];omega
      · have := lt (b*f.numerator) (by omega);omega

private def ascending (b c k : Nat) (rs : List Hit) :=
  (∀ h ∈ rs, k < weight h.value b c) ∧
  rs.Pairwise (fun x y => weight x.value b c < weight y.value b c)

private theorem tailAsc {b c k} {h : Hit} {rs : List Hit} (a : ascending b c k (h::rs)) :
    k < weight h.value b c ∧ ascending b c (weight h.value b c) rs :=
  ⟨a.1 _ (by simp),List.pairwise_cons.mp a.2⟩

private theorem asc (b c k : Nat) (rs : List Hit) : ascending b c k (records b c k rs) ∧
    (records b c k rs).Sublist rs := by
  induction rs generalizing k with
  | nil => simp [records,ascending]
  | cons h hs ih =>
    rw [records]
    split
    · rename_i lt
      obtain ⟨⟨lo,ord⟩,sub⟩ := ih (weight h.value b c)
      refine ⟨⟨?_,List.pairwise_cons.mpr ⟨lo,ord⟩⟩,sub.cons_cons _⟩
      intro x m
      rcases List.mem_cons.mp m with rfl|t
      · exact lt
      · exact Nat.lt_trans lt (lo _ t)
    · exact ⟨(ih k).1,(ih k).2.cons _⟩

private theorem preserve (b c v k : Nat) (rs : List Hit) (hv : k ≤ v) :
    lookup b c v (records b c k rs) = lookup b c v rs := by
  induction rs generalizing k with
  | nil => rfl
  | cons h hs ih =>
    rw [records];split
    · by_cases lt : v < weight h.value b c
      · simp [lookup,lt]
      · simpa [lookup,lt] using ih _ (Nat.le_of_not_lt lt)
    · have e : ¬v < weight h.value b c := by omega
      simpa [lookup,e] using ih k hv

theorem front01 (xs : List Piece) : F01 xs := by
  intro b c v
  unfold frontier
  rw [preserve _ _ _ _ _ (Nat.zero_le _)]
  simp only [lookup,rejected,costIff _ b c (min v c) (Nat.min_le_right v c)]

private theorem reach (b c k : Nat) (rs : List Hit) (a : ascending b c k rs)
    (h : Hit) (m : h ∈ rs) : ∃ v, k ≤ v ∧ v ≤ c ∧ lookup b c v rs = some h := by
  induction rs generalizing k with
  | nil => simp at m
  | cons r rs ih =>
    obtain ⟨lt,t⟩ := tailAsc a
    rcases List.mem_cons.mp m with e|u
    · subst h
      have := costLe r.value b c
      exact ⟨k,by omega,by omega,by simp [lookup,lt]⟩
    · obtain ⟨v,l,w,y⟩ := ih _ t u
      exact ⟨v,by omega,w,by simpa [lookup,Nat.not_lt_of_le l] using y⟩

theorem front02 (xs : List Piece) : F02 xs := by
  intro b c h
  constructor
  · intro m
    obtain ⟨v,_,le,r⟩ := reach b c 0 _ (asc _ _ _ _).1 h m
    exact ⟨v,le,by simpa [Nat.min_eq_left le,r,frontier] using (front01 xs b c v).symm⟩
  · rintro ⟨v,le,r⟩
    apply List.mem_of_find?_eq_some (p := fun t => decide (min v c < weight t.value b c))
    exact (front01 xs b c v).trans (by rwa [Nat.min_eq_left le])

theorem front03 (xs : List Piece) : F03 xs := by
  intro b c
  obtain ⟨a,s⟩ := asc b c 0 (emit origin xs)
  exact a.2.and (((span04 xs origin).sublist s).imp fun h => ⟨h.2,h.1⟩)

private theorem limit (b c k : Nat) (rs : List Hit) (a : ascending b c k rs) (hk : k ≤ c+1) :
    rs.length + k ≤ c+1 := by
  induction rs generalizing k with
  | nil => simpa
  | cons r rs ih =>
    obtain ⟨lt,t⟩ := tailAsc a
    have := ih _ t (costLe r.value b c)
    rw [List.length_cons];omega

theorem front04 (xs : List Piece) : F04 xs := by
  intro b c
  exact limit b c 0 _ (asc _ _ _ _).1 (Nat.zero_le _)

private theorem optimal (b c k : Nat) (xs ys : List Hit) (a : ascending b c k xs)
    (same : ∀ v, k ≤ v → v ≤ c → lookup b c v xs = lookup b c v ys) : xs.Sublist ys := by
  induction xs generalizing k ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨lt,t⟩ := tailAsc a
    have bound := costLe x.value b c
    have e : lookup b c k ys = some x := by
      rw [← same k (Nat.le_refl _) (by omega)]
      simp [lookup,lt]
    obtain ⟨_,p,q,rfl,lo⟩ := List.find?_eq_some_iff_append.mp e
    apply List.Sublist.trans _ (List.sublist_append_right p _)
    apply List.Sublist.cons_cons
    apply ih _ q t
    intro v l w
    have none : lookup b c v p = none := by
      apply List.find?_eq_none.mpr
      intro h m
      have z := lo h m
      simp at z ⊢
      omega
    have eq := same v (by omega) w
    unfold lookup at none eq
    simpa [lookup,List.find?_append,none,Nat.not_lt_of_le l] using eq

theorem front05 (xs : List Piece) : F05 xs := by
  intro b c rs
  constructor
  · rintro ⟨e,le⟩
    symm
    apply List.Sublist.eq_of_length_le _ le
    apply optimal b c 0 _ _ (asc _ _ _ _).1
    intro v _ w
    simpa [frontier,Nat.min_eq_left w] using (front01 xs b c v).trans (e v).symm
  · rintro rfl
    exact ⟨front01 _ _ _,Nat.le_refl _⟩

private theorem interval (b c k v : Nat) (xs : List Hit) (a : ascending b c k xs) (h : Hit) :
    lookup b c v xs = some h ↔
    h ∈ xs ∧ startOf b c h xs ≤ v ∧ v < weight h.value b c := by
  induction xs generalizing k with
  | nil => simp [lookup]
  | cons x xs ih =>
    obtain ⟨_,t⟩ := tailAsc a
    by_cases e : x = h
    · subst h
      have z : x ∉ xs := fun m => Nat.lt_irrefl _ (t.1 x m)
      have no : lookup b c v xs ≠ some x := fun r => z (List.mem_of_find?_eq_some r)
      unfold lookup at no
      by_cases lt : v < weight x.value b c <;> simp [lookup,startOf,lt,no]
    · have q := ih _ t
      unfold lookup at q
      by_cases lt : v < weight x.value b c
      · simp [lookup,startOf,lt,e,Ne.symm e,Nat.max_le,Nat.not_le_of_lt lt]
      · simp [lookup,startOf,lt,e,Ne.symm e,Nat.max_le,Nat.le_of_not_lt lt,q]

theorem front06 (xs : List Piece) : F06 xs := by
  intro b c v h
  rw [←front01 xs b c v]
  exact interval b c 0 _ _ (asc _ _ _ _).1 _

private theorem top (b c k v : Nat) (xs : List Hit) :
    stopAt b c k xs ≤ v ↔ k ≤ v ∧ lookup b c v xs = none := by
  induction xs generalizing k with
  | nil => simp [stopAt,lookup]
  | cons x xs ih =>
    rw [stopAt,ih]
    by_cases lt : v < weight x.value b c
    · simp [lookup,lt,Nat.max_le,Nat.not_le_of_lt lt]
    · simp [lookup,lt,Nat.max_le,Nat.le_of_not_lt lt]

theorem front07 (xs : List Piece) : F07 xs := by
  intro b c v
  rw [top,←front01 xs b c v]
  simp

private theorem survive (rs : List Hit) (b c k j : Nat) (le : j ≤ k) (p : Hit → Bool) :
    ((records b c k rs).filter p).Sublist (records b c j (rs.filter p)) := by
  induction rs generalizing k j with
  | nil => simp [records]
  | cons h hs ih =>
    by_cases ph : p h = true
    · by_cases lt : k < weight h.value b c
      · have also := Nat.lt_of_le_of_lt le lt
        simpa [records,ph,lt,also] using (ih _ _ (Nat.le_refl (weight h.value b c))).cons_cons h
      · by_cases also : j < weight h.value b c
        · simpa [records,ph,lt,also] using (ih k (weight h.value b c) (by omega)).cons h
        · simpa [records,ph,lt,also] using ih k j le
    · by_cases lt : k < weight h.value b c
      · simpa [records,ph,lt] using ih (weight h.value b c) j (by omega)
      · simpa [records,ph,lt] using ih k j le

theorem front08 (xs : List Piece) : F08 xs := by
  intro b c cuts
  unfold frontier invalidate
  rw [mask01 xs]
  apply survive _ _ _ _ _ (Nat.le_refl _)

private theorem kept (p q : Hit → Bool) (ys : List Hit)
    (ok : ∀ x, ys.find? p = some x → q x = true) :
    ys.find? p = (ys.filter q).find? p := by
  induction ys with
  | nil => rfl
  | cons y ys ih =>
    by_cases e : p y = true
    · have t := ok y (by simp [e]);simp [t,e]
    · have t := ih (by simpa [e] using ok)
      cases z : q y <;> simpa [e,z] using t

theorem front09 (xs : List Piece) : F09 xs := by
  intro b c cuts
  constructor
  · intro eq h m t
    obtain ⟨v,le,r⟩ := (front02 xs b c _).mp m
    have u := (eq v).symm
    rw [Nat.min_eq_left le,r] at u
    exact ((mask02 xs cuts h).mp t).2 (List.mem_of_find?_eq_some u)
  · intro ok v
    unfold rejected invalidate
    rw [mask01 xs]
    apply kept
    intro x e
    have m := (front02 xs b c x).mpr ⟨_,Nat.min_le_right _ _,e⟩
    have present := List.mem_of_find?_eq_some e
    have a : x ∈ emit origin (invalidate xs cuts) := by
      apply Classical.byContradiction;intro no
      exact ok x m ((mask02 xs cuts _).mpr ⟨present,no⟩)
    unfold invalidate at a
    rw [mask01 xs] at a
    exact (List.mem_filter.mp a).2

theorem front10 (xs : List Piece) : F10 xs := by
  intro b c k
  let p := fun h => decide (startOf b c h (frontier xs b c) ≤ k)
  have sm : sameReport xs b (min k c) ((frontier xs b c).filter p) := by
    intro v
    let u := min v (min k c)
    have le : u ≤ c := by unfold u;omega
    have bound : u ≤ min k c := Nat.min_le_right _ _
    have cmp : (fun h : Hit => decide (u < weight h.value b (min k c))) =
        (fun h : Hit => decide (u < weight h.value b c)) := by
      funext h;rw [costIff _ _ _ _ bound,costIff _ _ _ _ le]
    have cert : lookup b c u (frontier xs b c) = rejected xs u b := by
      simpa [Nat.min_eq_left le] using front01 xs b c u
    change lookup b (min k c) u _ = _
    unfold lookup
    rw [cmp,←cert]
    symm
    apply kept
    intro h e
    have intervalLeft := (front06 xs b c u h).mp (by rw [Nat.min_eq_left le,←cert];exact e)
    apply decide_eq_true
    have := intervalLeft.2.1;omega
  have nd : (frontier xs b c).Nodup :=
    (front03 xs b c).imp (fun e h => by rw [h] at e;exact Nat.lt_irrefl _ e.1)
  symm
  apply (front05 xs b (min k c) _).mp
  refine ⟨sm,List.Nodup.length_le_of_subset (nd.filter p) ?_⟩
  intro h mem
  obtain ⟨m,t⟩ := List.mem_filter.mp mem
  have w := of_decide_eq_true t
  obtain ⟨v,le,r⟩ := (front02 xs b c h).mp m
  obtain ⟨_,lo,hi⟩ := (front06 xs b c v h).mp (by rwa [Nat.min_eq_left le])
  let u := startOf b c h (frontier xs b c)
  have ue : min u c = u := by unfold u;omega
  apply (front02 xs b _ _).mpr
  refine ⟨u,by unfold u;omega,?_⟩
  have rep := (front06 xs b c u h).mpr ⟨m,by rw [ue];exact Nat.le_refl _,by unfold u;omega⟩
  rwa [ue] at rep

end RuleSpan
#print axioms RuleSpan.front01
#print axioms RuleSpan.front02
#print axioms RuleSpan.front03
#print axioms RuleSpan.front04
#print axioms RuleSpan.front05
#print axioms RuleSpan.front06
#print axioms RuleSpan.front07
#print axioms RuleSpan.front08
#print axioms RuleSpan.front09
#print axioms RuleSpan.front10

/-! Controls: "more than half" and "at least half" give different tables at exactly half. -/
example : RuleSpan.weight ⟨1,2,.strict⟩ 10 20 = 6 ∧ RuleSpan.weight ⟨1,2,.inclusive⟩ 10 20 = 5 := by decide
example : ¬ RuleSpan.sameReport [⟨"1/2",some ⟨1,2,.strict⟩⟩] 10 20 (RuleSpan.frontier [⟨"1/2",some ⟨1,2,.inclusive⟩⟩] 10 20) :=
  fun h => absurd (h 5) (by decide +kernel)
