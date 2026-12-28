-- proof-id: pf-9638f69e2ddd
import Std
/- On a fixed reading and event. Incoming edges are the already applicable
controls **between these applicable rules**; there is no hidden priority default. -/
namespace Priority
variable {V : Type}
abbrev Graph (V : Type) := V → List V
abbrev Val (V : Type) := V → Bool

def step (g : Graph V) (x : Val V) (v : V) : Bool := !(g v).any x

def Agrees (g : Graph V) (x : Val V) :=
  ∀ v, x v = true ↔ ∀ u ∈ g v, x u = false

theorem step_spec {g : Graph V} {x : Val V} {v : V} :
    step g x v = true ↔ ∀ u ∈ g v, x u = false := by
  simp [step]

theorem fixed {g : Graph V} {x : Val V} : Agrees g x ↔ x = step g x := by
  unfold Agrees
  simp only [←step_spec, Bool.eq_iff_iff.symm]
  exact funext_iff.symm

/-- This order records only increases in a proposed set of winners. -/
def Below (x y : Val V) := ∀ v, x v = true → y v = true

theorem reverses (g : Graph V) {x y : Val V} (h : Below x y) :
    Below (step g y) (step g x) := by
  intro v e; rw [step_spec] at *
  intro u m; specialize h u; specialize e u m; simp_all

theorem monotoneTwo (g : Graph V) {x y : Val V} (h : Below x y) :
    Below (step g (step g x)) (step g (step g y)) := reverses g (reverses g h)

def round (g : Graph V) : Nat → Val V
  | 0 => fun _ => false
  | n+1 => step g (round g n)

theorem sandwich {g : Graph V} {x : Val V} (h : Agrees g x) (n : Nat) :
    Below (round g (2*n)) x ∧ Below x (round g (2*n+1)) := by
  have f := fixed.mp h
  induction n with
  | zero =>
    have t : Below (round g 0) x := by simp [Below, round]
    have k := reverses g t; rw [←f] at k
    exact ⟨t,k⟩
  | succ n ih =>
    have t := reverses g ih.2; rw [←f] at t
    have k := reverses g t; rw [←f] at k
    rw [show 2*(n+1) = 2*n+1+1 by omega]
    exact ⟨t,k⟩

/-- Stop only when every bit agrees; a local agreement does not prove existence. -/
theorem stop (g : Graph V) (n : Nat) (e : round g (2*n) = round g (2*n+1)) :
    Agrees g (round g (2*n)) ∧ ∀ x, Agrees g x → x = round g (2*n) := by
  refine ⟨fixed.mpr e,?_⟩
  intro x h; have a := sandwich h n; rw [←e] at a
  funext v; exact Bool.eq_iff_iff.mpr ⟨a.2 v,a.1 v⟩

variable {g : Graph V} {r : V → Nat}
def Ranked (g : Graph V) (r : V → Nat) := ∀ v u, u ∈ g v → r u < r v

theorem enough (h : Ranked g r) (v : V) (m n : Nat)
    (a : r v < m) (b : r v < n) : round g m v = round g n v := by
  induction m generalizing v n with
  | zero => omega
  | succ m ih =>
    cases n with
    | zero => omega
    | succ n =>
      have t : ∀ u ∈ g v, round g m u = round g n u := by
        intro u e; have := h v u e; exact ih u n (by omega) (by omega)
      rw [Bool.eq_iff_iff,round,round,step_spec,step_spec]
      exact ⟨fun k u e => by rw [←t u e]; exact k u e,
        fun k u e => by rw [t u e]; exact k u e⟩

theorem bounded (h : Ranked g r) (n : Nat) (cap : ∀ v, r v < 2*n) :
    Agrees g (round g (2*n)) ∧ ∀ x, Agrees g x → x = round g (2*n) := by
  apply stop; funext v; exact enough h v _ _ (cap v) (Nat.lt_succ_of_lt (cap v))

/-- If every displaced rule also has a directly undefeated reason against it,
there is no need to ask whether the legal convention allows reinstatement. -/
def killed (g : Graph V) : Val V := fun v => (g v).isEmpty

def Direct (g : Graph V) := ∀ v, g v ≠ [] → ∃ u ∈ g v, g u = []

theorem shortcut : Agrees g (killed g) ↔ Direct g := by
  unfold Agrees Direct
  simp only [killed,List.isEmpty_iff]
  constructor
  · intro h v e; have w := mt (h v).mpr e
    simpa using w
  · intro h v; constructor
    · intro e u m; simp [e] at m
    · intro e; apply Classical.byContradiction; intro n; obtain ⟨u,m,a⟩ := h v n; have z := e u m; simp [a] at z

theorem exact (h : Direct g) {x : Val V} (p : Agrees g x) : x = killed g := by
  funext v; rw [Bool.eq_iff_iff,p,killed,List.isEmpty_iff]
  constructor
  · intro t; apply Classical.byContradiction; intro a; obtain ⟨u,m,e⟩ := h v a
    have b : x u = true := (p u).mpr (by simp [e])
    rw [t u m] at b; contradiction
  · intro e; simp [e]

/-- A top-ranked attacker of *each* lower rank qualifies. A merely adjacent
order is not enough. -/
theorem highest (score : V → Int) : ∀ l : List V, l ≠ [] → ∃ u ∈ l, ∀ w ∈ l, score w ≤ score u
  | [a], _ => ⟨a, by simp, by simp⟩
  | a :: b :: l, _ => by
    obtain ⟨u,m,h⟩ := highest score (b :: l) (by simp)
    by_cases k : score a ≤ score u
    · exact ⟨u, List.mem_cons_of_mem _ m, fun w e => (List.mem_cons.1 e).elim (fun e => e ▸ k) (h w)⟩
    · exact ⟨a, List.mem_cons_self, fun w e => (List.mem_cons.1 e).elim (fun e => e ▸ Int.le_refl _)
        fun e => Int.le_trans (h w e) (by omega)⟩

/-- No single highest rank is needed: the list of attackers is finite, so one of them ranks highest. -/
theorem ranks_any {score : V → Int} (covers : ∀ u v, u ∈ g v ↔ score v < score u) : Direct g := by
  intro v e; obtain ⟨u,m,h⟩ := highest score (g v) e
  refine ⟨u,m,?_⟩
  apply Classical.byContradiction; intro ne; obtain ⟨w,k⟩ := List.exists_mem_of_ne_nil _ ne
  have a := (covers w u).mp k; have b := (covers u v).mp m
  have := h w ((covers w v).mpr (by omega)); omega

theorem ranks {score : V → Int} (top : V) (_hi : ∀ v, score v ≤ score top)
    (covers : ∀ u v, u ∈ g v ↔ score v < score u) : Direct g := ranks_any covers

/-- Neither reinstatement nor transitivity may be silently presumed. -/
def three : Graph (Fin 3) := fun v => if v.val = 0 then [] else if v.val = 1 then [0] else [1]

theorem restored : killed three 2 = false ∧ round three 4 2 = true ∧
    round three 4 = round three 5 := by
  refine ⟨rfl,rfl,?_⟩
  funext v; match v with | 0 | 1 | 2 => rfl

/- Cyclic schedules: one feasible assignment, by itself, is insufficient.
To split enumeration by parts one must pass the boundary as an input. -/
def closed (g : Graph V) (s : V → Bool) :=
  ∀ v, s v = true → ∀ u ∈ g v, s u = true

def ValidOn (g : Graph V) (x : Val V) (s : V → Bool) :=
  ∀ v, s v = true → (x v = true ↔ ∀ u ∈ g v, x u = false)

theorem stitch {s : V → Bool} (c : closed g s) {x y : Val V}
    (left : ValidOn g x s) (right : ValidOn g y (fun i => !s i))
    (boundary : ∀ v, s v = false → ∀ u ∈ g v, s u = true → x u = y u) :
    Agrees g (fun v => if s v then x v else y v) := by
  intro v; dsimp only; cases k : s v with
  | true =>
    rw [ite_eq_left rfl,left v k]; constructor
    · intro h u m; simp [c v k u m, h u m]
    · intro h u m; simpa [c v k u m] using h u m
  | false =>
    have t (u : V) (m : u ∈ g v) : (if s u then x u else y u) = y u := by
      split; · exact boundary v k u m (by assumption)
      · rfl
    rw [ite_eq_right (by simp),right v (by simp [k])]; constructor
    · intro h u m; rw [t u m]; exact h u m
    · intro h u m; rw [←t u m]; exact h u m

end Priority
#print axioms Priority.monotoneTwo
#print axioms Priority.sandwich
#print axioms Priority.stop
#print axioms Priority.enough
#print axioms Priority.bounded
#print axioms Priority.shortcut
#print axioms Priority.exact
#print axioms Priority.ranks
#print axioms Priority.restored
#print axioms Priority.stitch
