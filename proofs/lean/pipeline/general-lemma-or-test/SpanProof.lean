-- proof-id: pf-1462e7834106
/- No law is encoded here. Properties S01 ... of cutting a text into numbered spans: every reported position returns exactly the quoted
words, in order and without overlap. The statements are in `Packet`. -/
import Packet
namespace RuleSpan

private theorem step (c : Cursor) (s t : String) :
    advance (advance c s) t = advance c (s ++ t) := by
  simp [advance,Nat.add_assoc]

@[simp] private theorem empty (c : Cursor) : advance c "" = c := by
  simp [advance]

@[simp] private theorem hd (p : Piece) (ps : List Piece) :
    printText (p :: ps) = p.text ++ printText ps := by
  simp [printText]

@[simp] private theorem nil : printText [] = "" := rfl

private theorem cat (ps qs : List Piece) :
    printText (ps ++ qs) = printText ps ++ printText qs := by
  simp [printText, String.join_append]

theorem span01 (xs : List Piece) : S01 xs := by
  intro ys c
  induction xs generalizing c with
  | nil => simp [emit]
  | cons x xs ih => cases h : x.mark <;> simp [emit,h,ih,step]

private theorem trace (xs : List Piece) (c : Cursor) (h : Hit) (m : h ∈ emit c xs) :
    ∃ (p q : List Piece) (s : String),
    xs = p ++ ⟨s,some h.value⟩ :: q ∧ h.lo = advance c (printText p) ∧
    h.hi = advance h.lo s := by
  induction xs generalizing c with
  | nil => simp [emit] at m
  | cons x xs ih =>
    have lift (r : h ∈ emit (advance c x.text) xs) := ih _ r
    have tail (r : h ∈ emit (advance c x.text) xs) :
        ∃ (p q : List Piece) (s : String),
        x::xs = p ++ ⟨s,some h.value⟩ :: q ∧ h.lo = advance c (printText p) ∧
        h.hi = advance h.lo s := by
      obtain ⟨p,q,s,e,lo,hi⟩ := lift r
      exact ⟨x::p,q,s,congrArg (List.cons x) e,by rw [lo,step,hd],hi⟩
    cases x with | mk s f =>
      cases f with
      | none => exact tail m
      | some v =>
        simp [emit] at m
        rcases m with rfl | hm
        · exact ⟨[],xs,s,rfl,by simp,rfl⟩
        · exact tail hm

theorem span02 (xs : List Piece) : S02 xs := by
  intro c h
  refine ⟨trace xs c h,?_⟩
  rintro ⟨p,q,s,rfl,lo,hi⟩
  rw [span01 p, ← lo]
  exact List.mem_append_right _ (List.mem_cons.mpr (.inl (by rw [← hi])))

private theorem extractC (a b d : String) :
    String.ofList (((a ++ (b ++ d)).toList.drop a.length).take b.length) = b := by
  rw [String.toList_append, List.drop_left' String.length_toList,
      String.toList_append, List.take_left' String.length_toList,String.ofList_toList]

private theorem extractB (a b d : String) :
    (a ++ (b ++ d)).toUTF8.extract a.utf8ByteSize (a.utf8ByteSize + b.utf8ByteSize) =
      b.toUTF8 := by
  simp only [String.toUTF8_eq_toByteArray,String.toByteArray_append,← String.size_toByteArray]
  exact (ByteArray.extract_append_size_add (a:=a.toByteArray) (i:=0)
    (b:=b.toByteArray ++ d.toByteArray) (j:=b.toByteArray.size)).trans
    (ByteArray.extract_append_eq_left rfl)

theorem span03 (xs : List Piece) : S03 xs := by
  intro h m
  obtain ⟨p,q,s,rfl,lo,hi⟩ := trace xs origin h m
  refine ⟨p,q,s,rfl,?_⟩
  simp only [Hit.chars,Hit.bytes,cat,hd,hi,lo,advance,origin,Nat.zero_add,Nat.add_sub_cancel_left]
  exact ⟨extractC _ _ _,extractB _ _ _⟩

theorem span04 (xs : List Piece) : S04 xs := by
  intro c
  induction xs generalizing c with
  | nil => simp [emit]
  | cons x xs ih =>
    cases hm : x.mark with
    | none => simpa [emit,hm] using ih (advance c x.text)
    | some v =>
      simp only [emit,hm,List.pairwise_cons]
      refine ⟨?_,ih _⟩
      intro h m
      obtain ⟨_,_,_,_,lo,_⟩ := trace _ _ _ m
      simp [lo,advance]

theorem span05 (xs : List Piece) : S05 xs := by
  intro c k
  induction xs generalizing c with
  | nil => simp [emit]
  | cons x xs ih =>
    have s : advance (c.shift k) x.text = (advance c x.text).shift k := by
      simp [advance,Cursor.shift,Nat.add_assoc]
    cases h : x.mark <;> simp [emit,h,s,ih,Hit.shift]

theorem span06 (xs : List Piece) : S06 xs := by
  intro c
  induction xs generalizing c with
  | nil => simp [emit]
  | cons x xs ih =>
    cases h : x.mark <;> by_cases t : x.text = "" <;>
      simp [emit,h, t,ih,Hit.positive,advance,Nat.pos_iff_ne_zero,
        String.utf8ByteSize_eq_zero_iff]

private theorem select (i : Nat) (hits : List Hit)
    (pw : hits.Pairwise (fun a b => a.hi.cp ≤ b.lo.cp ∧ a.hi.byte ≤ b.lo.byte))
    (h : Hit) (m : h ∈ hits) (lo : h.lo.byte ≤ i) (hi : i < h.hi.byte) :
    hits.find? (Hit.contains i) = some h := by
  obtain ⟨p,q,rfl⟩ := List.mem_iff_append.mp m
  refine List.find?_eq_some_iff_append.mpr ⟨by simp [Hit.contains,lo,hi],p,q,rfl,?_⟩
  intro a ma
  have e := (List.pairwise_append.mp pw).2.2 a ma h (by simp)
  simp only [Hit.contains,Bool.not_eq_true',decide_eq_false_iff_not]
  omega

theorem span07 (xs : List Piece) : S07 xs := by
  intro i h
  constructor
  · intro e
    exact ⟨List.mem_of_find?_eq_some e,of_decide_eq_true (List.find?_some (p:=Hit.contains i) (a:=h) e)⟩
  · rintro ⟨m,lo,hi⟩
    exact select i _ (span04 xs origin) h m lo hi

private theorem gap (xs : List Piece) (i : Nat) (c : Cursor) (lower : c.byte ≤ i) :
    (emit c xs).find? (Hit.contains i) = none ↔
      c.byte + (printText xs).utf8ByteSize ≤ i ∨ ∃ (p q : List Piece) (s : String),
      xs = p ++ ⟨s,none⟩ :: q ∧ c.byte + (printText p).utf8ByteSize ≤ i ∧
        i < c.byte + (printText p).utf8ByteSize + s.utf8ByteSize := by
  induction xs generalizing c with
  | nil => simp [emit,lower]
  | cons x xs ih =>
    let d := advance c x.text
    have move (p : List Piece) : c.byte + (printText (x::p)).utf8ByteSize =
        d.byte + (printText p).utf8ByteSize := by simp [d,advance,Nat.add_assoc]
    rw [move]
    by_cases after : d.byte ≤ i
    · have r : (emit c (x::xs)).find? (Hit.contains i) = (emit d xs).find? (Hit.contains i) := by
        cases hm : x.mark <;> simp [emit,hm,Hit.contains,←show d = advance c x.text from rfl, Nat.not_lt.mpr after]
      rw [r,ih d after]
      apply or_congr_right
      constructor
      · rintro ⟨p,q,s,e,a,b⟩
        exact ⟨x::p,q,s,congrArg (List.cons x) e,by rw [move];exact a,by rw [move];exact b⟩
      · rintro ⟨_|⟨y,p⟩,q,s,e,a,b⟩
        · simp at e
          simp [e.1,d,advance] at b after
          omega
        · simp at e
          rw [← e.1] at a b
          rw [move] at a b
          exact ⟨p,q,s,e.2,a,b⟩
    · have inside := Nat.lt_of_not_ge after
      have miss : (emit c (x::xs)).find? (Hit.contains i) = none ↔ x.mark = none := by
        cases hm : x.mark with
        | some f =>
          simp [emit,hm,Hit.contains,lower,←show d = advance c x.text from rfl,inside]
        | none =>
          refine ⟨fun _ => rfl, fun _ => ?_⟩
          apply List.find?_eq_none.mpr
          simp only [emit,hm]
          intro h m
          obtain ⟨_,_,_,_,lo,_⟩ := trace _ _ _ m
          simp only [Hit.contains,lo,advance,decide_eq_true_eq]
          simp only [d,advance] at inside
          omega
      rw [miss]
      constructor
      · intro hm
        exact .inr ⟨[],xs,x.text,by simp [←hm],by simpa using lower,by simpa [d,advance] using inside⟩
      · rintro (r | ⟨_|⟨y,p⟩,q,s,e,a,b⟩)
        · omega
        · simp at e
          rw [e.1]
        · simp at e
          rw [← e.1] at a b
          rw [move] at a
          omega

theorem span08 (xs : List Piece) : S08 xs := by
  intro i
  simpa [origin,atByte] using gap xs i origin (Nat.zero_le i)

private theorem clear (xs : List Piece) (c : Cursor) (v b : Nat) :
    (emit c xs).find? (fun h => !(h.value.applies v b)) = none ↔
    ∀ p ∈ xs, ∀ f : Fraction, p.mark = some f → f.applies v b = true := by
  rw [List.find?_eq_none]
  constructor
  · intro all p pm f he
    obtain ⟨l,r,rfl⟩ := List.mem_iff_append.mp pm
    let d := advance c (printText l)
    have m : (⟨d,advance d p.text,f⟩ : Hit) ∈ emit c (l ++ p :: r) := by
      rw [span01 l]
      apply List.mem_append_right
      simp [emit,he,d]
    simpa using all _ m
  · intro all h m
    obtain ⟨l,r,s,rfl,_,_⟩ := trace _ _ _ m
    have ok := all ⟨s,some h.value⟩ (by simp) _ rfl
    simp [ok]

theorem span09 (xs : List Piece) : S09 xs := clear xs origin

private theorem first (xs : List Piece) (c : Cursor) (v b : Nat) (h : Hit)
    (e : (emit c xs).find? (fun h => !(h.value.applies v b)) = some h) :
    ∃ (p q : List Piece) (s : String), xs = p ++ ⟨s,some h.value⟩ :: q ∧
    h.lo = advance c (printText p) ∧ h.hi = advance h.lo s ∧
    h.value.applies v b = false ∧
    ∀ t ∈ p, ∀ f : Fraction, t.mark = some f → f.applies v b = true := by
  induction xs generalizing c with
  | nil => simp [emit] at e
  | cons x xs ih =>
    by_cases ok : ∀ f : Fraction, x.mark = some f → f.applies v b = true
    · have r : (emit (advance c x.text) xs).find? (fun h => !(h.value.applies v b)) = some h := by
        cases m : x.mark with
        | none => simpa [emit,m] using e
        | some f => simpa [emit,m,ok _ m] using e
      obtain ⟨p,q,s,eq,lo,hi,bad,pass⟩ := ih _ r
      refine ⟨x::p,q,s,congrArg (List.cons x) eq,by rw [hd,lo,step],hi,bad,?_⟩
      intro t mt
      rcases List.mem_cons.mp mt with rfl | mt
      · exact ok
      · exact pass _ mt
    · cases x with | mk s f =>
        cases f with
        | none => simp at ok
        | some f =>
          simp at ok
          simp [emit,ok] at e
          subst h
          exact ⟨[],xs,s,rfl,by simp,rfl,ok,by simp⟩

theorem span10 (xs : List Piece) : S10 xs := by
  intro v b h
  refine ⟨first xs origin v b h,?_⟩
  rintro ⟨p,q,s,rfl,lo,hi,bad,pass⟩
  unfold rejected
  rw [span01 p, List.find?_append,(clear p origin v b).mpr pass, ←lo]
  simp [emit,bad,←hi]

end RuleSpan

/-! Controls: after a letter of two bytes the byte position and the letter position differ, and a span that mixes them up is not one of the spans. -/
example : (⟨⟨1,2⟩,⟨4,5⟩,⟨1,2,.strict⟩⟩ : RuleSpan.Hit) ∈ RuleSpan.emit RuleSpan.origin [⟨"é",none⟩,⟨"1/2",some ⟨1,2,.strict⟩⟩] := by decide +kernel
example : (⟨⟨1,1⟩,⟨4,4⟩,⟨1,2,.strict⟩⟩ : RuleSpan.Hit) ∉ RuleSpan.emit RuleSpan.origin [⟨"é",none⟩,⟨"1/2",some ⟨1,2,.strict⟩⟩] := by decide +kernel
