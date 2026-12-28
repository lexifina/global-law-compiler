-- proof-id: pf-df820cd14c54
/-! Canada, Canada Not-for-profit Corporations Act (S.C. 2009, c. 23), read with a permitted constitution in which only class A votes and the board
decides who joins class A. All directors and class A members are gone; 20 members of class B, without votes, remain.
Moves: the directors take in voters, the voters elect directors, the board fills a vacancy, and the court appoints directors under s. 132(3), which
applies when there are neither directors nor members.
Proved (`invariant`): while a class B member remains, no director and no voter can come into office. The other theorems are the controls: the last
member leaving, "members" read as voting members, or one voter or director supplied from outside, each ends the deadlock.
Assumed: the court's general powers (s. 224) are not modelled. -/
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

/-- General: with none of the four ways out, the corporation stays stuck. -/
theorem invariant_of {p : Options} (h1 : p.lastExit = false) (h2 : p.narrowMembers = false)
    (h3 : p.supplyVoter = false) (h4 : p.supplyDirector = false) {s} (r : Reach p s) : stuck s := by
  induction r with
  | init => unfold stuck; decide
  | next _ step ih =>
    unfold stuck at *
    obtain ⟨d, v, b⟩ := ih
    cases step <;> grind

theorem invariant {s} (r : Reach {} s) : stuck s := invariant_of rfl rfl rfl rfl r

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
/-- Exact: a director or a voter can come into office iff at least one of the four ways out is open. -/
theorem reach_iff (p : Options) : (∃ s, Reach p s ∧ (s.director = true ∨ s.voter = true)) ↔
    p.lastExit = true ∨ p.narrowMembers = true ∨ p.supplyVoter = true ∨ p.supplyDirector = true := by
  constructor
  · rintro ⟨s, r, q⟩
    apply Classical.byContradiction
    intro no
    simp only [not_or, Bool.not_eq_true] at no
    have ⟨d, v, _⟩ := invariant_of no.1 no.2.1 no.2.2.1 no.2.2.2 r
    simp [d, v] at q
  · rintro (h | h | h | h)
    · have e : Reach p ⟨false,false,0,false⟩ := .next .init (.lose _ _ (by decide) (by decide) (.inr (.inr h)))
      exact ⟨_, .next e (.rescue _ rfl rfl (.inl rfl)), .inl rfl⟩
    · exact ⟨_, .next .init (.rescue _ rfl rfl (.inr h)), .inl rfl⟩
    · exact ⟨{ start with voter := true }, .next .init (by grind [Move]), .inr rfl⟩
    · exact ⟨_, .next .init (.fill _ (.inr h)), .inl rfl⟩
#print axioms reach_iff
