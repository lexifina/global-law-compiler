-- proof-id: pf-36e99c531fed
/- No law is encoded here. Properties M01 ... of masking: what is lost or kept when a text is cut at given places, with exact
counts of the spans affected. The statements are in `PacketV`. -/
import PacketV
import SpanProof
namespace RuleSpan

theorem mask01 (xs : List Piece) : M01 xs := by
  intro cuts c
  induction xs generalizing c with
  | nil => rfl
  | cons p ps ih =>
    cases mk : p.mark <;> cases t : touched cuts c (advance c p.text) <;>
      simp [mask,emit,mk,t,suspect,ih]

private theorem affected_iff (xs : List Piece) (cuts : List Nat) (h : Hit) :
    h ∈ affected xs cuts ↔ h ∈ emit origin xs ∧ suspect cuts h = true := by
  have aux : ∀ i h, atByte xs i = some h ↔ h ∈ emit origin xs ∧ h.lo.byte ≤ i ∧ i < h.hi.byte := span07 xs
  simp only [affected,List.mem_filterMap,aux,suspect,touched,List.any_eq_true,decide_eq_true_eq]
  constructor
  · rintro ⟨i,m,o,y⟩
    exact ⟨o,i,m,y⟩
  · rintro ⟨o,i,m,y⟩
    exact ⟨i,m,o,y⟩

theorem mask02 (xs : List Piece) : M02 xs := by
  intro cuts h
  rw [affected_iff,invalidate,mask01 xs cuts origin,List.mem_filter]
  grind

theorem mask03 (xs : List Piece) : M03 xs := by
  intro cuts i
  apply Option.ext
  intro h
  rw [span07,Option.filter_eq_some_iff,span07,decide_eq_true_eq,affected_iff,invalidate,mask01 xs cuts origin,List.mem_filter]
  grind

private theorem equalIf (xs : List Piece) (c : Cursor) (a b : List Nat)
    (same : ∀ h ∈ emit c xs, suspect a h = suspect b h) : mask a c xs = mask b c xs := by
  induction xs generalizing c with
  | nil => rfl
  | cons p ps ih =>
    cases mk : p.mark with
    | none =>
      have hs := ih (advance c p.text) (by simpa [emit,mk] using same)
      simp [mask,mk,hs]
    | some v =>
      simp only [emit,mk,List.forall_mem_cons] at same
      have e := same.1
      unfold suspect at e
      simp [mask,ih _ same.2,e]

theorem mask04 (xs : List Piece) : M04 xs := by
  intro a b
  constructor
  · intro eq h
    rw [mask02 xs,mask02 xs,eq]
  · intro eq
    refine equalIf xs origin a b ?_
    intro h m
    have e := eq h
    simp only [affected_iff,m,true_and] at e
    exact Bool.eq_iff_iff.mpr e

private theorem dedupLoop (xs acc : List Hit) (nd : acc.Nodup) :
    (List.eraseDupsBy.loop (· == ·) xs acc).Nodup := by
  induction xs generalizing acc with
  | nil =>
    simp only [List.eraseDupsBy.loop,List.Nodup,List.pairwise_reverse]
    exact List.Pairwise.imp (fun h => Ne.symm h) nd
  | cons h t ih =>
    rw [List.eraseDupsBy.loop]
    split
    · exact ih acc nd
    · apply ih
      rw [List.nodup_cons]
      refine ⟨?_,nd⟩
      intro m
      have y : acc.any (h == ·) = true := List.any_eq_true.mpr ⟨h,m,by simp⟩
      rename_i e
      exact Bool.false_ne_true (e.symm.trans y)

private theorem positiveND (xs : List Piece) (p : Hit → Bool)
    (pos : ∀ h, p h = true → h.lo.byte < h.hi.byte) :
    ((emit origin xs).filter p).Nodup := by
  have ord := List.Pairwise.filter p (span04 xs origin)
  rw [List.Nodup,List.pairwise_iff_getElem]
  intro i j u w lt e
  have z := (List.pairwise_iff_getElem.mp ord i j u w lt).2
  rw [e] at z
  exact Nat.not_lt_of_le z (pos _ (List.mem_filter.mp (List.getElem_mem w)).2)

private theorem balance (l : List Hit) (p : Hit → Bool) :
    l.length = (l.filter p).length + (l.filter fun h => !p h).length := by
  induction l with
  | nil => rfl
  | cons x xs ih => cases a : p x <;> simp [a] <;> omega

private theorem countLoss (xs : List Piece) (cuts : List Nat) :
    lost xs cuts = ((emit origin xs).filter (suspect cuts)).length := by
  rw [lost,invalidate,mask01 xs cuts origin]
  have := balance (emit origin xs) (suspect cuts)
  omega

theorem mask05 (xs : List Piece) : M05 xs := by
  intro cuts
  rw [countLoss]
  have u : ∀ h, h ∈ (emit origin xs).filter (suspect cuts) ↔
      h ∈ (affected xs cuts).eraseDups := by
    intro h
    rw [List.mem_filter,List.mem_eraseDups,affected_iff]
  apply Nat.le_antisymm
  · refine (positiveND xs _ ?_).length_le_of_subset (fun {h} m => (u h).mp m)
    intro h s
    obtain ⟨i,_,e⟩ := List.any_eq_true.mp s
    exact Nat.lt_of_le_of_lt (of_decide_eq_true e).1 (of_decide_eq_true e).2
  · exact (dedupLoop (affected xs cuts) [] (by simp)).length_le_of_subset
      (fun {h} m => (u h).mpr m)

private theorem inclusionExclusion (xs : List Hit) (p q : Hit → Bool) :
    (xs.filter fun h => p h || q h).length + (xs.filter fun h => p h && q h).length =
    (xs.filter p).length + (xs.filter q).length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => cases a : p x <;> cases b : q x <;> simp [a,b] <;> omega

theorem mask06 (xs : List Piece) : M06 xs := by
  intro a b
  let c := a.filter (fun i => (atByte xs i).any (fun h => decide (h ∈ affected xs b)))
  have union : suspect (a ++ b) = fun h => suspect a h || suspect b h := by
    funext h
    simp [suspect,touched]
  have inter : (emit origin xs).filter (suspect c) =
      (emit origin xs).filter (fun h => suspect a h && suspect b h) := by
    apply List.filter_congr
    intro h m
    apply Bool.eq_iff_iff.mpr
    have pa := affected_iff xs a h
    have pb := affected_iff xs b h
    have pc := affected_iff xs c h
    simp only [m,true_and] at pa pb pc
    rw [Bool.and_eq_true,← pa,← pb,← pc]
    simp only [c,affected,List.mem_filterMap,List.mem_filter]
    constructor
    · rintro ⟨i,⟨u,k⟩,r⟩
      exact ⟨⟨i,u,r⟩,by simpa [r,affected,List.mem_filterMap] using k⟩
    · rintro ⟨⟨i,u,r⟩,k⟩
      exact ⟨i,⟨u,by simpa [r,affected,List.mem_filterMap] using k⟩,r⟩
  rw [countLoss,countLoss,countLoss,countLoss,union,inter]
  exact inclusionExclusion _ _ _

theorem mask07 (xs : List Piece) : M07 xs := by
  intro cuts v b
  rw [rejected,invalidate,mask01 xs cuts origin,List.find?_eq_none]
  simp only [affected_iff,List.mem_filter,Bool.not_eq_true]
  grind

private theorem edit (xs : List Piece) (c : Cursor) (cuts : List Nat) (v b : Nat)
    (valid : ∀ h ∈ emit c xs, h.positive = true → suspect cuts h = !(h.value.applies v b)) :
    mask cuts c xs = xs.map (fun p => if p.text = "" then p else
    {p with mark := p.mark.filter (fun f => f.applies v b)}) := by
  induction xs generalizing c with
  | nil => rfl
  | cons p ps ih =>
    have tail := ih (advance c p.text) (by
      intro h m
      exact valid h (by cases k : p.mark <;> simp [emit,k,m]))
    cases k : p.mark with
    | none => simp only [mask,tail,List.map_cons,k,ite_self,Option.filter_none]; split <;> simp [← k]
    | some f =>
      by_cases t : p.text = ""
      · rw [mask,List.map_cons,tail,ite_eq_left t]
        have z : touched cuts c (advance c p.text) = false := by simp [t,touched,advance]
        simp [z]
      have m := valid ⟨c,advance c p.text,f⟩ (by simp [emit,k]) (by
        simp [Hit.positive,advance,Nat.pos_iff_ne_zero,String.utf8ByteSize_eq_zero_iff,t])
      simp only [suspect] at m
      cases u : f.applies v b <;> simp [mask,tail,m,t,k,Option.filter,u]

theorem mask10 (xs : List Piece) : M10 xs := by
  intro v b
  apply edit
  intro h m pos
  apply Bool.eq_iff_iff.mpr
  have hit (x : Hit) (xmem : x ∈ emit origin xs) (xp : x.positive = true) :
      atByte xs x.lo.byte = some x :=
    (span07 xs _ _).mpr ⟨xmem,Nat.le_refl _,of_decide_eq_true xp⟩
  have e := affected_iff xs (dropPositive xs v b) h
  simp only [m,true_and] at e
  rw [←e]
  simp only [affected,dropPositive,List.mem_filterMap,List.mem_map,List.mem_filter,Bool.and_eq_true]
  constructor
  · rintro ⟨_,⟨x,⟨mx,px,bad⟩,rfl⟩,z⟩
    rw [hit x mx px] at z
    cases z
    exact bad
  · exact fun bad => ⟨_,⟨h,⟨m,pos,bad⟩,rfl⟩,hit h m pos⟩

private theorem clear_if (xs : List Piece) (v b : Nat)
    (ok : ∀ f : Fraction, ⟨"",some f⟩ ∈ xs → f.applies v b = true) :
    rejected (invalidate xs (dropPositive xs v b)) v b = none := by
  rw [mask10 xs,span09]
  intro p m f mark
  obtain ⟨⟨s,t⟩,mem,rfl⟩ := List.mem_map.mp m
  by_cases h : s = ""
  · subst s
    simp at mark
    subst t
    exact ok _ mem
  · simp [h] at mark
    exact mark.2

private theorem indelible (xs : List Piece) (f : Fraction) (cuts : List Nat) (c : Cursor)
    (m : ⟨"",some f⟩ ∈ xs) : (⟨"",some f⟩ : Piece) ∈ mask cuts c xs := by
  induction xs generalizing c with
  | nil => simp at m
  | cons p ps ih =>
    rw [mask]
    rcases List.mem_cons.mp m with e|t
    · subst p
      simp [touched,advance]
    · exact List.mem_cons_of_mem _ (ih _ t)

theorem mask08 (xs : List Piece) : M08 xs := by
  intro v b
  constructor
  · rintro ⟨cuts,good⟩ f m
    exact (span09 _ _ _).mp good _ (indelible xs f cuts origin m) f rfl
  · exact fun ok => ⟨_,clear_if xs v b ok⟩

theorem mask09 (xs : List Piece) : M09 xs := by
  intro v b n
  constructor
  · rintro ⟨cuts,h,good⟩
    refine ⟨?_,clear_if xs v b ((mask08 xs v b).mp ⟨_,good⟩)⟩
    rw [dropPositive,List.length_map]
    apply Nat.le_trans _ (Nat.le_trans (List.length_filterMap_le (atByte xs) cuts) h)
    change _ ≤ (affected xs cuts).length
    apply (positiveND _ _ _).length_le_of_subset
    · intro x m
      simp at m
      exact (mask07 xs cuts v b).mp good _ m.1 m.2.2
    · intro x m
      exact of_decide_eq_true (Bool.and_eq_true_iff.mp m).1
  · exact fun h => ⟨_,h⟩

end RuleSpan
#print axioms RuleSpan.mask01
#print axioms RuleSpan.mask02
#print axioms RuleSpan.mask03
#print axioms RuleSpan.mask04
#print axioms RuleSpan.mask05
#print axioms RuleSpan.mask06
#print axioms RuleSpan.mask07
#print axioms RuleSpan.mask08
#print axioms RuleSpan.mask09
#print axioms RuleSpan.mask10

/-! Controls: a cut at the last byte of a span loses it, a cut one byte later does not. -/
example : RuleSpan.lost [⟨"é",none⟩,⟨"1/2",some ⟨1,2,.strict⟩⟩] [4] = 1 ∧ RuleSpan.lost [⟨"é",none⟩,⟨"1/2",some ⟨1,2,.strict⟩⟩] [5] = 0 := by decide +kernel
