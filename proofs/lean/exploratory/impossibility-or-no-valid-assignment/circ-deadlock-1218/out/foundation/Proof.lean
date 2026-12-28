-- proof-id: pf-7d60ccf35f2b
/-! Canada, Asia-Pacific Foundation of Canada Act (R.S.C. 1985, c. A-13), s. 9: directors are (a) appointed by the Governor in Council on the
recommendation of the Minister "after the Minister has consulted with the Board", (b) "appointed by the Board", or (c) the President.
State: whether any director is in office, the Board has been consulted, a recommendation is ready. Each constructor of `Run` is one way
the Act lets the state change; `losses` allows any loss.
Proved (`closed`): once no director is in office, none can come into office. `withVoice` and `withDirector` are the controls: a substitute for
the Board, or one director from outside these rules, ends the deadlock.
Assumed: consultation needs a Board that has at least one member. The vacancy is a case put to the text, not an event that happened. -/
-- Upper envelope of ordinary operations, not a test for valid quorums.
structure Situation where
  seat : Bool
  heard : Bool  -- consultation satisfied, not assent or even a response
  ready : Bool  -- recommendation available

structure Relief where
  substitute : Bool := false -- authorized voice, excuse or effective notice
  install : Bool := false -- independent source of one director

def empty : Situation := ⟨false,false,false⟩
inductive Run (r : Relief) : Situation → Prop where
  | initial : Run r empty
  | recommend {s} : Run r s → Run r {s with ready := true}
  | consult {s} : Run r s → (s.seat = true ∨ r.substitute = true) → Run r {s with heard := true}
  | federal {s} : Run r s → s.heard = true → s.ready = true → Run r {s with seat := true}
  | provincialConsultsThenBoard {s} : Run r s → s.seat = true → Run r {s with seat := true}
  | president {s} : Run r s → s.seat = true → Run r {s with seat := true}
  | outside {s} : Run r s → r.install = true → Run r {s with seat := true}
  | losses {s t} : Run r s → (t.seat = true → s.seat = true) →
      (t.heard = true → s.heard = true) → Run r t

/-- General: with neither a substitute for the Board nor a director from outside, no director comes into office. -/
theorem closed_of {r : Relief} (hs : r.substitute = false) (hi : r.install = false) {s} (h : Run r s) :
    s.seat = false ∧ s.heard = false := by
  induction h with
  | initial => exact ⟨rfl,rfl⟩
  | recommend _ ih => exact ih
  | consult _ hc ih => simp [ih.1, hs] at hc
  | federal _ hc _ ih => simp [ih.2] at hc
  | provincialConsultsThenBoard _ hs ih | president _ hs ih => simp [ih.1] at hs
  | outside _ hx => simp [hi] at hx
  | @losses s t _ a b ih =>
    simp [ih.1, ih.2] at a b
    exact ⟨a,b⟩

theorem closed {s} (h : Run {} s) : s.seat = false ∧ s.heard = false := closed_of rfl rfl h

theorem withVoice : Run {substitute := true} ⟨true,true,true⟩ :=
  Run.federal (Run.recommend (Run.consult Run.initial (.inr rfl))) rfl rfl

theorem withDirector : Run {install := true} ⟨true,true,true⟩ :=
  Run.federal (Run.recommend (Run.consult (Run.outside Run.initial rfl) (.inl rfl))) rfl rfl
#print axioms closed
#print axioms withVoice
#print axioms withDirector
/-- Exact: a director can come into office iff there is a substitute for the Board or a director from outside. -/
theorem reach_iff (r : Relief) : (∃ s, Run r s ∧ s.seat = true) ↔ r.substitute = true ∨ r.install = true := by
  constructor
  · rintro ⟨s, h, q⟩
    cases a : r.substitute with
    | true => exact .inl rfl
    | false =>
      cases b : r.install with
      | true => exact .inr rfl
      | false => rw [(closed_of a b h).1] at q; exact Bool.noConfusion q
  · rintro (h | h)
    · exact ⟨_, Run.federal (Run.recommend (Run.consult Run.initial (.inr h))) rfl rfl, rfl⟩
    · exact ⟨_, Run.outside Run.initial h, rfl⟩
#print axioms reach_iff
