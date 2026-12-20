-- proof-id: pf-df820cd14c54
-- Lean 4 core. Predicate bits mean at least one holder, not a quorum.
structure State where
  director : Bool
  voter : Bool
  other : Nat
  meeting : Bool
  deriving DecidableEq, Repr

def start : State := ⟨false, false, 20, false⟩
-- Flags summarize successful exceptional relief or a different construction.
structure Options where
  lastExit : Bool := false
  narrowMembers : Bool := false
  supplyVoter : Bool := false
  supplyDirector : Bool := false

-- Deliberate upper bound: even unconditional meeting, one survivor
-- sufficient to act, no notice, consent or quorum obstacles.
inductive Move (p : Options) : State → State → Prop where
  | call (s) : Move p s {s with meeting := true}
  | lose (s t : State) (hd : t.director = true → s.director = true)
      (hv : t.voter = true → s.voter = true)
      (hb : t.other > 0 ∨ s.other = 0 ∨ p.lastExit = true) : Move p s t
  | admit (s : State) (h : s.director = true ∨ p.supplyVoter = true) :
      Move p s {s with voter := true}
  | elect (s : State) (h : s.voter = true) (m : s.meeting = true) :
      Move p s {s with director := true}
  | written (s : State) (h : s.voter = true) : Move p s {s with director := true}
  | fill (s : State) (h : s.director = true ∨ p.supplyDirector = true) :
      Move p s {s with director := true}
  | rescue (s : State) (hd : s.director = false) (hv : s.voter = false)
      (hm : s.other = 0 ∨ p.narrowMembers = true) : Move p s {s with director := true}

inductive Reach (p : Options) : State → Prop where
  | init : Reach p start
  | next {s t} : Reach p s → Move p s t → Reach p t

def stuck (s : State) := s.director = false ∧ s.voter = false ∧ s.other > 0

theorem invariant {s} (r : Reach {} s) : stuck s := by
  induction r with
  | init => unfold stuck; decide
  | next _ step ih =>
    unfold stuck at *
    obtain ⟨d, v, b⟩ := ih
    cases step with
    | call => exact ⟨d, v, b⟩
    | lose t hd hv hb =>
      simp [d, v] at hd hv hb
      exact ⟨hd, hv, by omega⟩
    | admit h => simp [d] at h
    | elect h _ => simp [v] at h
    | written h => simp [v] at h
    | fill h => simp [d] at h
    | rescue _ _ h => simp at h; omega

theorem lastLeaves : Reach {lastExit := true} ⟨true,false,0,false⟩ := by
  have e : Reach {lastExit := true} ⟨false,false,0,false⟩ :=
    .next .init (.lose _ _ (by decide) (by decide) (by decide))
  exact .next e (.rescue _ rfl rfl (.inl rfl))

theorem readAsVoters : Reach {narrowMembers := true} ⟨true,false,20,false⟩ :=
  .next .init (.rescue _ rfl rfl (.inr rfl))

theorem getVoter : Reach {supplyVoter := true} ⟨true,true,20,true⟩ := by
  have a : Reach {supplyVoter := true} ⟨false,true,20,false⟩ :=
    .next .init (.admit _ (.inr rfl))
  exact .next (.next a (.call _)) (.elect _ rfl rfl)

theorem getDirector : Reach {supplyDirector := true} ⟨true,true,20,false⟩ := by
  have a : Reach {supplyDirector := true} ⟨true,false,20,false⟩ :=
    .next .init (.fill _ (.inr rfl))
  exact .next a (.admit _ (.inl rfl))
#print axioms invariant
#print axioms lastLeaves
#print axioms readAsVoters
#print axioms getVoter
#print axioms getDirector
