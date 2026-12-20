import Session
import EarliestC
namespace RuleSpan.Session
open Lex Compare

-- reference answer on literal occurrences in the text, even for overlapping keys
def allows (D : Book) (s : Text) (w : Poll) :=
  ∀ h : Fact, h.real D s → h.entry.label.applies w.votes w.base = true

def changed (D : Book) (s t : Text) (w : Poll) :=
  valid w ∧ allows D s w ∧ ¬ allows D t w

def first (D : Book) (s t : Text) (w : Poll) :=
  changed D s t w ∧ ¬ ∃ z, changed D s t z ∧ earlier z w

def flat (x : View) := x.cached.map fun h => (⟨String.ofList h.entry.key,some h.entry.label⟩ : Piece)

def probeChange (x y : View) := smallest (compile (flat x)) (compile (flat y))

private theorem values (x : View) (c : Cursor) (v b : Nat) :
    (emit c (flat x)).find? (fun h => !(h.value.applies v b)) = none ↔
    ∀ f ∈ x.cached, f.entry.label.applies v b = true := by
  obtain ⟨s,m⟩ := x
  simp only [flat]
  induction m generalizing c with
  | nil => simp [emit]
  | cons h m ih =>
    simp only [List.map_cons,emit,List.find?_cons]
    cases a : h.entry.label.applies v b <;> simp [a,ih]

theorem viewIff {D x} (u : ok D x) (w : Poll) :
    pass (flat x) w ↔ allows D x.raw w := by
  rw [pass,rejected,values]
  unfold ok Exact at u
  simp only [allows, u]

theorem atIff {D x y} (u : ok D x) (v : ok D y) (w : Poll) :
    probeChange x y = some w ↔ first D x.raw y.raw w := by
  rw [probeChange,cut04 _ _ _]
  simp only [separates,first,changed,viewIff u,viewIff v]

private theorem leastPair (P : Poll → Prop) (u : ∃ z, P z) :
    ∃ w, P w ∧ ¬ ∃ z, P z ∧ earlier z w := by
  -- A well-founded lexicographic induction also works for votes larger than base.
  have step : ∀ a b, P ⟨b,a⟩ → ∃ w, P w ∧ ¬ ∃ z, P z ∧ earlier z w := by
    intro a; induction a using Nat.strongRecOn with
    | ind a ha =>
      intro b; induction b using Nat.strongRecOn with
      | ind b hb =>
        intro h
        by_cases k : ∃ z, P z ∧ earlier z ⟨b,a⟩
        · rcases k with ⟨⟨j,i⟩,r,d|⟨d,f⟩⟩
          · exact ha i d j r
          · change i = a at d; subst i; exact hb j f r
        · exact ⟨_,h,k⟩
  rcases u with ⟨⟨j,i⟩,r⟩; exact step i j r

theorem noChange {D x y} (u : ok D x) (v : ok D y) :
    probeChange x y = none ↔ ¬ ∃ w, changed D x.raw y.raw w := by
  constructor
  · intro h k
    obtain ⟨w,s⟩ := leastPair _ k
    rw [(atIff u v w).mpr s] at h; contradiction
  · intro h; cases k : probeChange x y with
    | none => rfl
    | some w => exact False.elim (h ⟨w,((atIff u v w).mp k).1⟩)

#print axioms atIff
#print axioms noChange
end RuleSpan.Session
