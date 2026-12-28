-- proof-id: pf-69ad854c52d4
import Juris.Intervals
namespace Choice
open Juris

/-- A *fixed* occasion, scope cell, clock convention and decision stage. The only
    open facts are which one of a finite list of responses occurs and its day,
    or no response (none). No partial responses, second chances or other clocks. -/
abbrev Reply := Option (Nat × Int)
structure Timed where
  actions : List Nat
  period : Band
  deriving Repr

def seen (p : Timed) : Reply → Bool
  | none => false
  | some (a,t) => decide (a ∈ p.actions ∧ p.period.1 ≤ t ∧ t ≤ p.period.2)

def legalMove (as : List Nat) (d : Band) : Reply → Prop
  | none => True
  | some (a,t) => a ∈ as ∧ hit d t

/-- Earliest representative of a calendar cell, including strict exits of upper bounds. -/
def edges (ps : List Timed) := ps.flatMap fun p => [p.period.1,p.period.2+1]

theorem slide (lo t : Int) (cuts : List Int) (h : lo ≤ t) :
    ∃ y ∈ lo :: cuts, lo ≤ y ∧ y ≤ t ∧ ∀ e ∈ cuts, e ≤ t → e ≤ y := by
  induction cuts with
  | nil => exact ⟨lo,by simp,Int.le_refl _,h,by simp⟩
  | cons e es ih =>
    obtain ⟨y,m,u,v,w⟩ := ih
    by_cases step : y < e ∧ e ≤ t
    · exact ⟨e,by simp,by omega,step.2,fun c h₁ h₂ =>
        (List.mem_cons.mp h₁).elim (fun z => by omega) (fun g => Int.le_trans (w c g h₂) (by omega))⟩
    · refine ⟨y,?_,u,v,fun c h₁ h₂ => ?_⟩
      · simp only [List.mem_cons] at m ⊢; rcases m with h|h; exact .inl h; exact .inr (.inr h)
      · exact (List.mem_cons.mp h₁).elim (fun z => by omega) (fun g => w c g h₂)

theorem preserve (ps : List Timed) (a : Nat) (t y : Int) (v : y ≤ t)
    (w : ∀ e ∈ edges ps, e ≤ t → e ≤ y) :
    ps.map (fun p => seen p (some (a,t))) = ps.map (fun p => seen p (some (a,y))) := by
  apply List.map_congr_left
  intro p m
  have l := w p.period.1 (List.mem_flatMap.mpr ⟨p,m,by simp⟩)
  have h := w (p.period.2+1) (List.mem_flatMap.mpr ⟨p,m,by simp⟩)
  have hl : p.period.1 ≤ t ↔ p.period.1 ≤ y := by omega
  have hh : t ≤ p.period.2 ↔ y ≤ p.period.2 := by omega
  simp [seen,hl,hh]

def scan (as : List Nat) (d : Band) (ps : List Timed) (alarm : List Bool → Bool) :=
  alarm (ps.map (seen · none)) || as.any fun a => (d.1 :: edges ps).any fun t =>
    decide (d.1 ≤ t ∧ t ≤ d.2) && alarm (ps.map (seen · (some (a,t))))

/-- The complete comparison need not enumerate a long calendar, regardless of
    the Boolean policy read out from the list (e.g. compliance AND deemed effect). -/
theorem exact_scan (as : List Nat) (d : Band) (ps : List Timed) (alarm : List Bool → Bool) :
    scan as d ps alarm = true ↔
      ∃ r, legalMove as d r ∧ alarm (ps.map (seen · r)) = true := by
  simp only [scan,Bool.or_eq_true,List.any_eq_true,Bool.and_eq_true,decide_eq_true_eq]
  constructor
  · rintro (h|⟨a,m,t,_,h,g⟩)
    · exact ⟨none,trivial,h⟩
    · exact ⟨some (a,t),⟨m,h⟩,g⟩
  · rintro ⟨_|⟨a,t⟩,h,g⟩
    · exact .inl g
    · obtain ⟨m,l,u⟩ := h
      obtain ⟨y,z,lo,v,w⟩ := slide d.1 t (edges ps) l
      exact .inr ⟨a,m,y,z,⟨lo,Int.le_trans v u⟩,by rw [←preserve ps a t y v w]; exact g⟩

/-- A printed duty and a separate consequence of inaction. Do not identify
    timely performance, breach and the effect achieved by a legal fiction. -/
def enacted (sign due : Timed) (r : Reply) := seen sign r || !(seen due r)
def permits (p : Timed) (a : Nat) (t : Int) := a ∈ p.actions ∧ hit p.period t

theorem distinction (s d : Timed) (as : List Nat) (cal : Band)
    (m : ∀ a ∈ as, ∀ t, hit cal t → permits s a t → permits d a t) :
    (∀ r, legalMove as cal r → enacted s d r = true) ↔
      ∀ a ∈ as, ∀ t, hit cal t → (permits s a t ↔ permits d a t) := by
  simp only [permits,hit] at m ⊢
  constructor
  · intro h a ha t ht
    have f := h (some (a,t)) ⟨ha,ht⟩
    simp only [enacted,seen,Bool.or_eq_true,Bool.not_eq_true',decide_eq_true_eq,decide_eq_false_iff_not] at f
    exact ⟨m a ha t ht,fun g => f.resolve_right (fun n => n g)⟩
  · rintro h (_|⟨a,t⟩) hr
    · rfl
    · have f := h a hr.1 t hr.2
      simp only [enacted,seen,Bool.or_eq_true,Bool.not_eq_true',decide_eq_true_eq,decide_eq_false_iff_not,f]; exact Classical.em _

def fit (as : List Nat) (d : Band) (ps : List Timed) :=
  ∃ a ∈ as, ∃ t, hit d t ∧ ∀ p ∈ ps, permits p a t

theorem separate (as : List Nat) (d : Band) (ps : List Timed) :
    fit as d ps ↔ (∃ a ∈ as, ∀ p ∈ ps, a ∈ p.actions) ∧
     (∀ p ∈ d :: ps.map Timed.period, ∀ q ∈ d :: ps.map Timed.period, ∃ t, hit p t ∧ hit q t) := by
  rw [helly1]
  constructor
  · rintro ⟨a,m,t,l,h⟩
    refine ⟨⟨a,m,fun p g => (h p g).1⟩,t,?_⟩
    rintro _ y
    rcases List.mem_cons.mp y with rfl|u
    · exact l
    · obtain ⟨p,v,rfl⟩ := List.mem_map.mp u; exact (h p v).2
  · rintro ⟨⟨a,m,f⟩,t,h⟩
    exact ⟨a,m,t,h d (by simp),fun p g => ⟨f p g,h _ (List.mem_cons_of_mem _ (List.mem_map.mpr ⟨p,g,rfl⟩))⟩⟩

theorem refusal_cover (as : List Nat) (ps : List Timed)
    (h : ¬ ∃ a ∈ as, ∀ p ∈ ps, a ∈ p.actions) :
    ∃ qs : List Timed, qs.length ≤ as.length ∧ (∀ p ∈ qs, p ∈ ps) ∧
      ∀ a ∈ as, ∃ p ∈ qs, a ∉ p.actions := by
  induction as with
  | nil => exact ⟨[],by simp⟩
  | cons a as ih =>
    have bad : ¬ ∀ p ∈ ps, a ∈ p.actions := fun g => h ⟨a,by simp,g⟩
    have witness : ∃ p ∈ ps, a ∉ p.actions := by
      apply Classical.byContradiction; intro no
      apply bad; intro p m; apply Classical.byContradiction; intro n; exact no ⟨p,m,n⟩
    obtain ⟨p,m,n⟩ := witness
    obtain ⟨qs,l,u,f⟩ := ih (by rintro ⟨b,w,y⟩; exact h ⟨b,by simp [w],y⟩)
    refine ⟨p::qs,by simpa using l,?_,?_⟩
    · intro r g; rcases List.mem_cons.mp g with rfl|x; exact m; exact u r x
    · intro b g; rcases List.mem_cons.mp g with rfl|x
      · exact ⟨p,by simp,n⟩
      · obtain ⟨r,e,j⟩ := f b x; exact ⟨r,by simp [e],j⟩

end Choice
#print axioms Choice.slide
#print axioms Choice.preserve
#print axioms Choice.exact_scan
#print axioms Choice.distinction
#print axioms Choice.separate
#print axioms Choice.refusal_cover

/-! Controls: testing the first day alone would miss the conflict that the scan finds, and an act outside the list gives none. -/
example : Choice.scan [1] (1,10) [⟨[1],(5,9)⟩] (·.all id) = true ∧ Choice.seen ⟨[1],(5,9)⟩ (some (1,1)) = false := by decide
example : Choice.scan [2] (1,10) [⟨[1],(5,9)⟩] (·.all id) = false := by decide
