-- proof-id: pf-39f02c59d605
-- Croatia NN 105/2025 no.1473. Ordinary domestic first applicant after transition.
-- Art 4: “Registar magistara logopedije Hrvatske komore logopeda (u daljnjem tekstu: Registar)”
structure Status where
  registered : Bool
  authorised : Bool
  deriving DecidableEq

-- Art 5(1): “završen sveučilišni integrirani prijediplomski i diplomski studij logopedije u Republici Hrvatskoj”
-- “znanje hrvatskog jezika” “članstvo u Hrvatskoj komori logopeda”
-- Grant all three to the witness (unemployed voluntary member: art 33(4) “su nezaposleni”).
structure Applicant where
  degree : Bool
  language : Bool
  member : Bool

def graduate : Applicant := ⟨true,true,true⟩
def initial : Status := ⟨false,false⟩
-- Art 5(1), last two separate items “– upis u Registar” “– odobrenje za samostalan rad.”
def conditions (a : Applicant) (s : Status) : Bool :=
  a.degree && a.language && a.member && s.registered && s.authorised

-- Art 39(2) “Upis u Registar obavlja se na zahtjev magistra logopedije koji ispunjava uvjete iz članka 5. ovoga Zakona.”
-- Any requests allowed. Evaluate applicant at the qualifying request, not after its effects.
-- Art 6(1) “Magistru logopedije koji je upisan u Registar Komora izdaje odobrenje za samostalan rad.”
-- Relax even this: allow authorisation together with entry. Allow losses, delays, retries.
def permitted (a : Applicant) (s t : Status) : Bool :=
  (!t.registered || s.registered || conditions a s) &&
  (!t.authorised || s.authorised || s.registered || t.registered)

inductive Reach (a : Applicant) : Status → Prop where
 | start : Reach a initial
 | step {s t} : Reach a s → permitted a s t = true → Reach a t

private theorem first (t : Status) : permitted graduate initial t = true → t = initial := by
  cases t with
  | mk r l => cases r <;> cases l <;> decide

-- Art 4 “ima odobrenje za samostalan rad i upisan je u Registar”
theorem blocked (t : Status) (h : Reach graduate t) : t = initial := by
  induction h with
  | start => rfl
  | step _ hp ih => rw [ih] at hp; exact first _ hp

theorem noPractice : ¬ Reach graduate ⟨true,true⟩ := by
  intro h
  have eq := blocked _ h
  contradiction

-- Control: a referral limited to the first three items would permit the two steps.
def limited (a : Applicant) (_s : Status) : Bool := a.degree && a.language && a.member
example : limited graduate initial = true ∧
    permitted graduate ⟨true,false⟩ ⟨true,true⟩ = true := by decide
#print axioms blocked
#print axioms noPractice

/-- Exact, every applicant whatever the degree, language or membership: only the starting status is ever reached. -/
theorem reach_iff (a : Applicant) (t : Status) : Reach a t ↔ t = initial := by
  have none : ∀ t, permitted a initial t = true → t = initial := by
    intro ⟨r, l⟩ hp
    cases r <;> cases l <;> simp [permitted, initial, conditions] at hp ⊢
  refine ⟨fun h => ?_, fun h => h ▸ .start⟩
  induction h with
  | start => rfl
  | step _ hp ih => rw [ih] at hp; exact none _ hp
/-- Entry judged on the first three items only (the control). -/
inductive ReachLimited (a : Applicant) : Status → Prop where
 | start : ReachLimited a initial
 | step {s t} : ReachLimited a s → ((!t.registered || s.registered || limited a s) &&
     (!t.authorised || s.authorised || s.registered || t.registered)) = true → ReachLimited a t
/-- Control: with the referral limited to the first three items the graduate reaches practice. -/
theorem limited_control : ReachLimited graduate ⟨true, true⟩ :=
  .step (.step .start (show _ = true by decide : _ = true) : ReachLimited graduate ⟨true, false⟩) (by decide)
#print axioms reach_iff
#print axioms limited_control
