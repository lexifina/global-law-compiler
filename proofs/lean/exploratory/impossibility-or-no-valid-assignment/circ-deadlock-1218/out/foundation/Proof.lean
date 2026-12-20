-- proof-id: pf-7d60ccf35f2b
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

theorem closed {s} (h : Run {} s) : s.seat = false ∧ s.heard = false := by
  induction h with
  | initial => exact ⟨rfl,rfl⟩
  | recommend _ ih => exact ih
  | consult _ hc ih => simp [ih.1] at hc
  | federal _ hc _ ih => simp [ih.2] at hc
  | provincialConsultsThenBoard _ hs ih | president _ hs ih => simp [ih.1] at hs
  | outside _ hx => contradiction
  | @losses s t _ a b ih =>
    simp [ih.1, ih.2] at a b
    exact ⟨a,b⟩

theorem withVoice : Run {substitute := true} ⟨true,true,true⟩ :=
  Run.federal (Run.recommend (Run.consult Run.initial (.inr rfl))) rfl rfl

theorem withDirector : Run {install := true} ⟨true,true,true⟩ :=
  Run.federal (Run.recommend (Run.consult (Run.outside Run.initial rfl) (.inl rfl))) rfl rfl
#print axioms closed
#print axioms withVoice
#print axioms withDirector
