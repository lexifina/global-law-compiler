import LinksE
namespace RuleSpan.Editor

private theorem byteUp (s : Tape) {i j : Nat} (lt : i < j) (le : j ≤ s.length) :
    (cursor (s.take i)).byte < (cursor (s.take j)).byte := by
  let t := (s.take j).drop i
  have pos : 0 < (String.ofList t).utf8ByteSize := by
    rw [Nat.pos_iff_ne_zero,Ne,String.utf8ByteSize_eq_zero_iff]
    intro z
    have e := congrArg (fun x : String => x.length) z
    simp [t,List.length_take,Nat.min_eq_left le] at e
    omega
  have cat : s.take j = s.take i ++ t := by
    have d := List.take_append_drop i (s.take j)
    rw [List.take_take,Nat.min_eq_left (Nat.le_of_lt lt)] at d
    exact d.symm
  rw [cat]; simpa [cursor,origin,advance] using pos

private theorem byteOrd (s : Tape) {i j : Nat} (il : i ≤ s.length) (jl : j ≤ s.length) :
    (cursor (s.take i)).byte < (cursor (s.take j)).byte ↔ i < j := by
  refine ⟨fun h => ?_,fun lt => byteUp s lt jl⟩
  rcases Nat.lt_trichotomy i j with e|e|e
  · exact e
  · subst i; omega
  · have b := byteUp s e il
    omega

private theorem atPoint (xs : List Piece) (i : Nat) (le : i ≤ (doc xs).length) (h : Hit) :
    owner xs (along ((doc xs).take i)) = some h ↔ h ∈ emit origin xs ∧
    ¬ before (along ((doc xs).take i)) (locate (doc xs) h.lo) ∧
      before (along ((doc xs).take i)) (locate (doc xs) h.hi) := by
  let s := doc xs
  have splitOk := (inv s (along (s.take i)) (s.take i) (s.drop i)).mpr
    ⟨(List.take_append_drop _ _).symm,rfl⟩
  change owner xs (along (s.take i)) = some h ↔ _
  unfold owner
  rw [splitOk]
  simp [(span07 xs (cursor (s.take i)).byte h),List.isEmpty_iff,List.drop_eq_nil_iff]
  constructor
  · rintro ⟨_,m,low,high⟩
    obtain ⟨⟨a,b⟩,⟨c,d⟩,_⟩ := measuredHit m
    refine ⟨m,?_⟩
    unfold locate
    rw [ordered _ le a,ordered _ le c]
    have u := byteOrd s le a
    have v := byteOrd s le c
    rw [b] at u; rw [d] at v
    omega
  · rintro ⟨m,low,high⟩
    obtain ⟨⟨a,b⟩,⟨c,d⟩,_⟩ := measuredHit m
    unfold locate at low high
    rw [ordered _ le a] at low; rw [ordered _ le c] at high
    have u := byteOrd s le a
    have v := byteOrd s le c
    rw [b] at u; rw [d] at v
    exact ⟨by dsimp [s]; omega,m,by omega,by omega⟩

theorem edit06 (xs : List Piece) : E06 xs := by
  intro p h
  by_cases atP : p ∈ index zero (doc xs)
  · obtain ⟨i,le,rfl⟩ := (indexed _ _).mp atP
    simp only [atP,true_and]; exact atPoint xs i le h
  · simp [owner,(missing _ _).mpr atP,atP]
end RuleSpan.Editor
