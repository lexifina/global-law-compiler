import Test
namespace RK
-- Additional check on the existing witness. District is part of each serial.
-- EKS §5 “ainult ühte”: 50 members per party/district, member 0 on both
-- lists; one independent outside all those blocks (RKVS §§27,29).
abbrev Person := Option (Party × Fin 50)
def resident : Person → Nat
  | none => 1050
  | some (p,i) => 50*p.val + i.val
def nominee (o : Option Party) : Person := o.map (fun p => (p,0))
theorem separate (x y : Person) (e : resident x = resident y) : x = y := by
  rcases x with _|⟨p,i⟩ <;> rcases y with _|⟨q,j⟩ <;>
    simp only [resident] at e <;> simp [Fin.ext_iff] <;> (try constructor) <;> omega
theorem nominations (x y : Option Party) (e : resident (nominee x) = resident (nominee y)) : x = y := by
  have h := separate _ _ e
  cases x <;> cases y <;> simp [nominee] at h ⊢ <;> assumption
-- §§1,37–39,57 “üks hääl”, “ühe ... kandidaadi registreerimisnumbri”.
-- Index papers AND participating voters by the same district-local serial.
-- The type contains 100 papers per party and 420 for the independent.
abbrev Mark := Sum (Party × Fin 100) (Fin 420)
def serial : Mark → Nat
  | .inl (p,i) => 100*p.val + i.val
  | .inr i => 2100 + i.val
def choice : Mark → Option Party
  | .inl (p,_) => some p
  | .inr _ => none
theorem onceOnly (x y : Mark) (e : serial x = serial y) : x = y := by
  rcases x with ⟨p,i⟩|i <;> rcases y with ⟨q,j⟩|j <;>
    simp only [serial] at e <;> simp [Fin.ext_iff] <;> (try constructor) <;> omega
theorem covers (d : District) (i : Nat) (h : i < castCount examplePoll d) :
    ∃ x, serial x = i := by
  change i < 2520 at h
  by_cases u : i < 2100
  · exact ⟨.inl (⟨i/100, by omega⟩, ⟨i%100, by omega⟩), by simp only [serial]; omega⟩
  · exact ⟨.inr ⟨i-2100, by omega⟩, by simp only [serial]; omega⟩
theorem fits (d : District) (r : Person) (m : Mark) :
    resident r < examplePoll.roll d ∧ serial m < examplePoll.papers d ∧
    serial m < examplePoll.roll d ∧ examplePoll.blank d = 0 ∧
    ∀ c, number c = number (d,choice m) → c = (d,choice m) := by
  obtain ⟨_,a,b,c,_⟩ := admissible.2.2.2.2 d
  change 1051 ≤ examplePoll.roll d at a
  change 2520 ≤ examplePoll.papers d at b
  change 2520 ≤ examplePoll.roll d at c
  have hr : resident r < 1051 := by rcases r with _|⟨p,i⟩ <;> simp only [resident] <;> omega
  have hm : serial m < 2520 := by rcases m with ⟨p,i⟩|i <;> simp only [serial] <;> omega
  exact ⟨Nat.lt_of_lt_of_le hr a, Nat.lt_of_lt_of_le hm b, Nat.lt_of_lt_of_le hm c,
    rfl, fun z => unique z _⟩
-- §62(3) “75 protsenti”: even dropping the national district gate does
-- not produce a local party award at these scores.
theorem checkedPoll : (∀ d, 100 * examplePoll.listVotes d * seats examplePoll d <
    75 * valid examplePoll d) ∧
    (∀ d r m, resident r < examplePoll.roll d ∧ serial m < examplePoll.papers d) ∧
    (∀ b, bases examplePoll b → ∀ k, district examplePoll b k →
      ∀ aw, ¬ distribution examplePoll b k aw) := by
  exact ⟨by decide +kernel, fun d r m => ⟨(fits d r m).1,(fits d r m).2.1⟩, poll⟩
end RK
#print axioms RK.nominations
#print axioms RK.onceOnly
#print axioms RK.covers
#print axioms RK.fits
#print axioms RK.checkedPoll
