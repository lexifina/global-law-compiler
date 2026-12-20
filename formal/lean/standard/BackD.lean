import SafetyD
namespace RuleSpan.Lex
open List
variable {D : Book} {ps : List Piece}

theorem emission (i : Nat) (xs : List Piece) :
    (∀ h ∈ emitFacts i xs, i ≤ h.atCp) ∧ (emitFacts i xs).Pairwise (fun h k => h.stop ≤ k.atCp) := by
  induction xs generalizing i with
  | nil => simp [emitFacts]
  | cons p ps ih =>
    obtain ⟨a,b⟩ := ih (i+p.text.length)
    have c : ∀ h ∈ emitFacts (i+p.text.length) ps, i ≤ h.atCp := fun h m =>
      Nat.le_trans (Nat.le_add_right _ _) (a h m)
    cases e : p.mark <;> simp [emitFacts,e,Fact.stop,String.length_toList]
    · exact ⟨c,b⟩
    · exact ⟨c,a,b⟩

theorem disjoint (ok : aligned D ps) : clean D (printText ps).toList = true := by
  rw [clean_iff]; intro h k u v l r
  obtain ⟨i,a,rfl⟩ := getElem_of_mem ((ok h).mpr u)
  obtain ⟨j,b,rfl⟩ := getElem_of_mem ((ok k).mpr v)
  have p := pairwise_iff_getElem.mp (emission 0 ps).2
  rcases Nat.lt_trichotomy i j with z|rfl|z
  · exact False.elim (Nat.not_lt_of_le (p i j a b z) r)
  · rfl
  · exact False.elim (Nat.not_lt_of_le (p j i b a z) l)

theorem marksND (ok : aligned D ps) : (emitFacts 0 ps).Nodup := by
  refine (emission 0 ps).2.imp_of_mem ?_
  intro h k m _ l e; subst k
  exact Nat.not_lt_of_le l (Fact.bound ((ok h).mp m)).1

private theorem recover (s t : Text) (ps : List Piece) (eq : s = t ++ (printText ps).toList) :
    (emitFacts t.length ps).map (Fact.hit s) = emit (advance origin (String.ofList t)) ps := by
  induction ps generalizing t with
  | nil => rfl
  | cons p ps ih =>
    rw [show printText (p::ps) = p.text ++ printText ps by simp [printText],String.toList_append,← append_assoc] at eq
    have recov := ih (t ++ p.text.toList) eq
    have pre : s.take t.length = t := by rw [eq,append_assoc,take_left]
    have adv : advance origin (String.ofList (t ++ p.text.toList)) = advance (advance origin (String.ofList t)) p.text := by
      simp [String.ofList_append,advance,origin]
    rw [adv,length_append,String.length_toList] at recov
    cases e : p.mark <;> simp [emit,emitFacts,e,recov,Fact.hit,pre]

theorem lex07 (D : Book) (ps : List Piece) : D07 D ps := by
  intro ok
  have m := (perm_ext_iff_of_nodup (lex01 D (printText ps).toList).2 (marksND ok)).mpr
    (fun h => found.trans (ok h).symm)
  have back := recover (printText ps).toList [] ps (by simp)
  rw [show advance origin (String.ofList []) = origin by decide] at back
  exact (m.map (Fact.hit (printText ps).toList)).trans (Perm.of_eq back)
end RuleSpan.Lex
