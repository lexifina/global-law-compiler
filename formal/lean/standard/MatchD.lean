import PacketD
namespace RuleSpan.Lex
open List
variable {h : Fact} {D : Book} {s : Text}

theorem positiveLen {α : Type} {xs : List α} (p : xs ≠ []) : 0 < xs.length := by
  cases xs <;> simp_all

theorem real_iff : h.real D s ↔ h.entry ∈ D ∧ h.entry.key ≠ [] ∧ h.entry.key <+: s.drop h.atCp := by
  refine and_congr_right fun _ => and_congr_right fun ne => ?_
  constructor
  · rintro ⟨l,r,e,rfl⟩
    rw [← e,List.append_assoc,List.drop_left]
    exact ⟨r,rfl⟩
  · intro p
    have b := p.length_le
    have := positiveLen ne
    rw [length_drop] at b
    refine ⟨s.take h.atCp,(s.drop h.atCp).drop h.entry.key.length,?_,?_⟩
    · rw [length_take]; omega
    · rw [List.append_assoc,prefix_iff_eq_append.mp p,take_append_drop]

theorem Fact.bound (p : h.real D s) : h.atCp < h.stop ∧ h.stop ≤ s.length := by
  obtain ⟨_,ne,q⟩ := real_iff.mp p
  have b := q.length_le
  rw [length_drop] at b
  have := positiveLen ne
  unfold Fact.stop; omega

theorem probe_iff {i : Nat} : h ∈ probe D s i ↔ h.real D s ∧ i = h.atCp := by
  rcases h with ⟨j,e⟩
  simp [probe,mem_filter,isPrefixOf_iff_prefix,real_iff]
  rintro rfl _ _; rfl

theorem area_iff {a n : Nat} : h ∈ area D s a n ↔ h.real D s ∧ a ≤ h.atCp ∧ h.atCp < a+n := by
  simp only [area,mem_flatMap,mem_range',probe_iff,Nat.one_mul]
  constructor
  · rintro ⟨_,⟨i,_,_⟩,p,_⟩; exact ⟨p,by omega,by omega⟩
  · rintro ⟨p,_,_⟩; exact ⟨h.atCp,⟨h.atCp-a,by omega,by omega⟩,p,rfl⟩

-- Generalized from MaskProof.dedupLoop (private, for Hit).
private theorem dedupLoop {α : Type} [BEq α] [LawfulBEq α] (xs acc : List α) (nd : acc.Nodup) :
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

theorem dedup {α : Type} [BEq α] [LawfulBEq α] (xs : List α) : xs.eraseDups.Nodup :=
  dedupLoop xs [] List.nodup_nil

theorem lex01 (D : Book) (s : Text) : D01 D s := by
  refine ⟨?_,dedup _⟩
  intro h
  rw [findAll,mem_eraseDups,area_iff]
  refine ⟨And.left, fun p => ⟨p,Nat.zero_le _,?_⟩⟩
  have := Fact.bound p; omega

theorem found : h ∈ findAll D s ↔ h.real D s := (lex01 D s).1 h
end RuleSpan.Lex
