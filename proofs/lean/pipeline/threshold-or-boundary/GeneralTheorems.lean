-- proof-id: pf-bb52f9ffff17
/- No law is encoded here. The exact specifications of the general checks collected in one file over `Library`: truth tables, readings,
chains, time limits, calendars and intervals. `Table`, `Reading`, `Paths` and `Checks` prove the same results over the split modules. -/
import Library
import Std
namespace Juris
theorem enum_complete (xs : List Nat) (v : State) : ∃ w ∈ enumerate xs, ∀ i ∈ xs, w i = v i := by
  induction xs with
  | nil => simp [enumerate]
  | cons x xs ih =>
    obtain ⟨w,h,a⟩ := ih
    refine ⟨fun y => if y=x then v x else w y,?_,?_⟩
    · simp only [enumerate,List.mem_flatMap]; refine ⟨w,h,?_⟩; cases v x <;> simp
    · intro i k; by_cases s : i=x
      · simp [s]
      · simp [s,a i ((List.mem_cons.mp k).resolve_left s)]
theorem covers (xs : List Nat) (v : State) : ∃ w ∈ table xs, ∀ i ∈ xs, w i = v i := by
  obtain ⟨w,h,e⟩ := enum_complete xs.eraseDups v
  exact ⟨w,h,fun i hi => e i (by simpa)⟩
theorem sat_spec (cs : Clauses) : unsat cs = true ↔ ¬∃ v, holds cs v := by
  rw [unsat,Bool.not_eq_true',← Bool.not_eq_true]; apply not_congr
  simp only [List.any_eq_true,List.all_eq_true,decide_eq_true_eq,holds]
  constructor
  · rintro ⟨v,_,p⟩; exact ⟨v,p⟩
  · rintro ⟨v,p⟩; obtain ⟨w,h,e⟩ := covers (names cs) v; refine ⟨w,h,?_⟩
    intro c k; obtain ⟨l,m,a⟩ := p c k
    exact ⟨l,m,(e _ (List.mem_map.mpr ⟨l,List.mem_flatten.mpr ⟨c,k,m⟩,rfl⟩)).trans a⟩
theorem fixed_local (rs : List Rule) (v w : State) (ok : ∀ i ∈ support rs, w i = v i)
    (s : fixes rs v) : fixes rs w := by
  intro r h
  rw [ok _ (List.mem_flatMap.mpr ⟨r,h,by simp⟩),s _ h]
  cases e : r.2 with
  | inl => rfl
  | inr l => simp only [right,ok l.1 (List.mem_flatMap.mpr ⟨r,h,by simp [e]⟩)]
theorem representative (rs : List Rule) (v : State) (h : fixes rs v) :
    ∃ w ∈ models rs, ∀ i ∈ support rs, w i = v i := by
  obtain ⟨w,m,e⟩ := covers (support rs) v
  refine ⟨w,?_,e⟩; simp only [models,List.mem_filter,List.all_eq_true,decide_eq_true_eq]
  exact ⟨m,fixed_local rs v w e h⟩
theorem fixed_spec (rs : List Rule) : (!uniqueModel rs) = true ↔
    ¬∃ v, fixes rs v ∧ ∀ w, fixes rs w → ∀ i ∈ support rs, v i = w i := by
  have sound (v : State) (m : v ∈ models rs) : fixes rs v := by
    simp only [models,List.mem_filter,List.all_eq_true,decide_eq_true_eq] at m; exact m.2
  rw [Bool.not_eq_true',←Bool.not_eq_true]; apply not_congr
  simp only [uniqueModel,List.any_eq_true,List.all_eq_true,decide_eq_true_eq]
  constructor
  · rintro ⟨v,m,p⟩; refine ⟨v,sound v m,?_⟩; intro w h i k
    obtain ⟨t,ht,e⟩ := representative rs w h; exact (p t ht i k).trans (e i k)
  · rintro ⟨v,s,p⟩; obtain ⟨w,m,e⟩ := representative rs v s; refine ⟨w,m,?_⟩
    intro t ht i k; exact (e i k).trans (p t (sound t ht) i k)
end Juris
namespace Juris
theorem join_exact (L : List Provision) (r : Reading) : collision L r ↔
    ∃ e f p q, active L r p e ∧ active L r q f ∧ decide (e = f) = true ∧ p.effect ≠ q.effect := by
  constructor
  · rintro ⟨e,p,q,h,k,d⟩; exact ⟨e,e,p,q,h,k,by simp,d⟩
  · rintro ⟨e,f,p,q,h,k,c,d⟩; have := of_decide_eq_true c; subst f; exact ⟨e,p,q,h,k,d⟩
variable {A : Type}
theorem robust_lead {ok bad : A → Prop} (h : robust ok bad) : lead ok bad := by
  obtain ⟨⟨a,s⟩,k⟩ := h; exact ⟨a,s,k a s⟩
theorem finite_readings (rs : List A) (ok bad : A → Prop) (vote : A → Bool)
    (coverage : ∀ a, a ∈ rs ↔ ok a) (cert : ∀ a ∈ rs, vote a = true ↔ bad a) :
    (rs ≠ [] ∧ rs.all vote = true) ↔ robust ok bad := by
  rw [List.all_eq_true]
  constructor
  · rintro ⟨hn,h⟩
    obtain ⟨a,ha⟩ := List.exists_mem_of_ne_nil rs hn
    exact ⟨⟨a,(coverage a).mp ha⟩, fun b hb => (cert b ((coverage b).mpr hb)).mp (h b ((coverage b).mpr hb))⟩
  · rintro ⟨⟨a,ha⟩,h⟩
    have m := (coverage a).mpr ha
    exact ⟨fun e => by simp [e] at m, fun b mb => (cert b mb).mpr (h b ((coverage b).mp mb))⟩
theorem missing_fact {B : Type} (view : A → B) (bad : A → Prop) (a b : A)
    (same : view a = view b) (yes : bad a) (no : ¬bad b) :
    ¬ ∃ decideText : B → Bool, ∀ x, decideText (view x) = true ↔ bad x := by
  rintro ⟨d,s⟩; apply no; apply (s b).mp; rw [← same]; exact (s a).mpr yes
theorem flat (base : Prop) (xs ys : List Prop) :
    ((base ∧ ¬∃ p ∈ xs, p) ∧ ¬∃ p ∈ ys, p) ↔ (base ∧ ¬∃ p ∈ xs ++ ys, p) := by
  simp only [List.mem_append]; grind
theorem return_exception : (True ∧ ¬(True ∧ ¬True)) ∧ ¬ (True ∧ ¬True ∧ ¬True) := by simp
theorem tie_criterion (xs : List (Int × Bool)) (a : Int × Bool) (h : top xs a) :
    (∃ u v, top xs u ∧ top xs v ∧ u.2 ≠ v.2) ↔
      ∃ b ∈ xs, b.1 = a.1 ∧ b.2 ≠ a.2 := by
  have eq : ∀ u, top xs u → u.1 = a.1 := fun u hu => Int.le_antisymm (h.2 u hu.1) (hu.2 a h.1)
  constructor
  · rintro ⟨u,v,hu,hv,d⟩
    by_cases e : u.2 = a.2
    · exact ⟨v,hv.1,eq v hv,fun s => d (e.trans s.symm)⟩
    · exact ⟨u,hu.1,eq u hu,e⟩
  · rintro ⟨b,m,e,d⟩
    exact ⟨b,a,⟨m,by rw [e]; exact h.2⟩,h,d⟩
end Juris
namespace Juris
variable {A : Type} [DecidableEq A]
theorem duplicate_spec (xs : List A) : dupTest xs = true ↔ ¬xs.Nodup := by
  induction xs with
  | nil => simp [dupTest]
  | cons a xs ih => simp only [dupTest,List.nodup_cons,Bool.or_eq_true,decide_eq_true_eq,ih]; grind
omit [DecidableEq A] in
theorem adjacent_spec (p : A → A → Bool) (xs : List A) :
    adj p xs = true ↔ ∃ l a b r, xs = l ++ a :: b :: r ∧ p a b = true := by
  induction xs with
  | nil => simp [adj]
  | cons x xs ih =>
    constructor
    · intro h
      cases xs with
      | nil => simp [adj] at h
      | cons y ys =>
        rw [adj, Bool.or_eq_true, ih] at h
        rcases h with h | ⟨l,a,b,r,e,h⟩
        · exact ⟨[],x,y,ys,rfl,h⟩
        · exact ⟨x::l,a,b,r,by simp [e],h⟩
    · rintro ⟨l,a,b,r,e,h⟩
      cases l with
      | nil => simp at e; rcases e with ⟨rfl,rfl⟩; simp [adj,h]
      | cons z zs =>
        simp at e; have k := ih.mpr ⟨zs,a,b,r,e.2,h⟩
        cases xs with
        | nil => simp [adj] at k
        | cons y ys => rw [adj,Bool.or_eq_true]; exact Or.inr k
theorem jump_spec (xs : List Int) : jumps xs = true ↔
    ∃ l a b r, xs = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b := by
  have h (a b : Int) : b > a + 1 ↔ ∃ z, a < z ∧ z < b := by
    constructor
    · intro g; exact ⟨a+1,by omega,g⟩
    · rintro ⟨z,g,j⟩; omega
  simp only [jumps, adjacent_spec, decide_eq_true_eq,h]
theorem doubled_spec (xs : List A) : doubled xs = true ↔ ∃ l a r, xs = l ++ a :: a :: r := by
  simp only [doubled,adjacent_spec, decide_eq_true_eq]; grind
theorem omission_spec (xs ys : List A) : dropOne xs ys = true ↔
    ∃ l a r, xs = l ++ r ∧ ys = l ++ a :: r := by
  induction ys generalizing xs with
  | nil => cases xs <;> simp [dropOne]
  | cons y ys ih =>
    constructor
    · intro h
      cases xs with
      | nil => simp [dropOne] at h; exact ⟨[],y,[],rfl,by simp [h]⟩
      | cons x xs =>
        simp only [dropOne,Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq,ih] at h
        rcases h with h | ⟨rfl,l,a,r,e,g⟩
        · exact ⟨[],y,ys,h,rfl⟩
        · exact ⟨x::l,a,r,by simp [e],by simp [g]⟩
    · rintro ⟨l,a,r,e,g⟩
      cases l with
      | nil => simp at e g; subst r; cases xs <;> simp [dropOne,g]
      | cons z l =>
        simp at g; subst xs; rw [List.cons_append,dropOne]
        simp [g.1,ih _ |>.mpr ⟨l,a,r,rfl,g.2⟩]
theorem compare_spec (a b : A) : pairDiff a b = true ↔ ¬∃ x, x=a ∧ x=b := by simp [pairDiff]
theorem calendar_spec (y m d : Nat) : badDate y m d = true ↔ ¬greg y m d := by
  simp only [badDate,decide_eq_true_eq,greg]; omega
end Juris
namespace Juris
theorem left_shift (lo x : Int) (ps : List Band) (h : lo ≤ x) (out : ∀ p ∈ ps, ¬hit p x) :
    ∃ y, lo ≤ y ∧ y ≤ x ∧ (y = lo ∨ ∃ p ∈ ps, y = p.2 + 1) ∧
      ∀ p ∈ ps, ∀ z, y ≤ z → z ≤ x → ¬hit p z := by
  induction ps with
  | nil => exact ⟨lo, (by omega), h, .inl rfl, by simp⟩
  | cons a ps ih =>
    obtain ⟨y,l,u,m,s⟩ := ih (fun p hp => out p (List.mem_cons_of_mem _ hp))
    have e := out a (by simp)
    by_cases below : a.2 < y ∨ x < a.1
    · refine ⟨y,l,u,?_,?_⟩
      · simp only [List.mem_cons]; grind
      · intro p hp z hz uz; rcases List.mem_cons.mp hp with rfl | k
        · unfold hit; omega
        · exact s p k z hz uz
    · unfold hit at e
      refine ⟨a.2 + 1,by omega,by omega,.inr ⟨a,by simp,rfl⟩,?_⟩
      intro p hp z hz uz; rcases List.mem_cons.mp hp with rfl | k
      · unfold hit; omega
      · exact s p k z (by omega) uz
theorem gap_cuts (d : Band) (ps : List Band) :
    (∃ x, uncovered d ps x) ↔ ∃ x ∈ pivots d ps, uncovered d ps x := by
  constructor
  · rintro ⟨x,⟨l,u⟩,out⟩
    obtain ⟨y,h,g,m,s⟩ := left_shift _ _ _ l out
    exact ⟨y,by simp [pivots]; grind,⟨h,Int.le_trans g u⟩,fun p hp => s p hp y (by omega) g⟩
  · rintro ⟨x,_,w⟩; exact ⟨x,w⟩
theorem miss_spec (p : Band) (x : Int) : miss p x = true ↔ ¬hit p x := by
  simp only [miss,decide_eq_true_eq,hit]; omega
theorem gap_verified (d : Band) (ps : List Band) :
    gapTest d ps = true ↔ ∃ x, uncovered d ps x := by
  have mt (x : Int) : miss d x = false ↔ hit d x := by rw [← Bool.not_eq_true, miss_spec]; simp
  rw [gap_cuts]; simp [gapTest, uncovered, miss_spec, mt]
theorem greatest_lower (a : Band) (ps : List Band) :
    ∃ p ∈ a::ps, ∀ q ∈ a::ps, q.1 ≤ p.1 := by
  induction ps generalizing a with
  | nil => exact ⟨a,by simp,by simp⟩
  | cons b ps ih =>
    obtain ⟨p,h,m⟩ := ih b
    by_cases d : a.1 ≤ p.1
    · exact ⟨p,List.mem_cons_of_mem _ h,fun q k => (List.mem_cons.mp k).elim (fun e => e ▸ d) (m q)⟩
    · exact ⟨a,by simp,fun q k => (List.mem_cons.mp k).elim (fun e => by rw [e]; omega)
        (fun n => Int.le_trans (m q n) (by omega))⟩
theorem helly1 (ps : List Band) :
    (∀ p ∈ ps, ∀ q ∈ ps, ∃ x, hit p x ∧ hit q x) ↔ ∃ x, ∀ p ∈ ps, hit p x := by
  constructor
  · intro h; cases ps with
    | nil => exact ⟨0,by simp⟩
    | cons a ps =>
      obtain ⟨p,hp,m⟩ := greatest_lower a ps
      refine ⟨p.1,fun q hq => ⟨m q hq,?_⟩⟩
      obtain ⟨x,⟨l,_⟩,_,u⟩ := h p hp q hq
      exact Int.le_trans l u
  · rintro ⟨x,h⟩; exact fun p hp q hq => ⟨x,h p hp,h q hq⟩
theorem not_halfplanes :
    (∃ x y : Int, 1 ≤ x ∧ 1 ≤ y) ∧ (∃ x y : Int, 1 ≤ x ∧ x+y ≤ 1) ∧
    (∃ x y : Int, 1 ≤ y ∧ x+y ≤ 1) ∧ ¬∃ x y : Int, 1 ≤ x ∧ 1 ≤ y ∧ x+y ≤ 1 := by
  exact ⟨⟨1,1,by decide⟩,⟨1,0,by decide⟩,⟨0,1,by decide⟩,by rintro ⟨x,y,h⟩;omega⟩
end Juris
namespace Juris
variable {V D : Type}
theorem part_pair (p q : Test V D) (s : V → Bool) (hp : localTo p s)
    (hq : localTo q (fun i => !s i)) :
    (∃ z, p z ∧ q z) ↔ (∃ x, p x) ∧ ∃ y, q y := by
  constructor
  · rintro ⟨z,h,k⟩; exact ⟨⟨z,h⟩,z,k⟩
  · rintro ⟨⟨x,h⟩,y,k⟩
    let z := fun v => if s v then x v else y v
    exact ⟨z,(hp x z (by intro i e; simp [z,e])).mp h,
      (hq y z (by intro i e; simp at e; simp [z,e])).mp k⟩
theorem component_core {G : Type} (p : G → Test V D) (owner : V → G)
    (separate : ∀ g x y, (∀ i, owner i = g → x i = y i) → (p g x ↔ p g y)) :
    (¬∃ x, ∀ g, p g x) ↔ ∃ g, ¬∃ x, p g x := by
  constructor
  · intro no; apply Classical.byContradiction; intro h
    have yes : ∀ g, ∃ x, p g x := fun g => Classical.byContradiction (fun k => h ⟨g,k⟩)
    let w := fun g => Classical.choose (yes g)
    let z := fun i => w (owner i) i
    exact no ⟨z,fun g => (separate g (w g) z (by intro i e; simp [z,e])).mp (Classical.choose_spec (yes g))⟩
  · rintro ⟨g,h⟩ ⟨x,k⟩; exact h ⟨x,k g⟩
theorem inconsistent_subset (large small : List (Test V D))
    (h : ∀ c ∈ small, c ∈ large) (cert : ¬∃ x, ∀ c ∈ small, c x) :
    ¬∃ x, ∀ c ∈ large, c x := by
  rintro ⟨x,y⟩; exact cert ⟨x,fun c k => y c (h c k)⟩
theorem path_sound {e : V → V → Int → Prop} {i j : V} {b : Int}
    (h : BoundPath e i j b) (x : V → Int) (sat : ∀ a d n, e a d n → x a - x d ≤ n) :
    x i - x j ≤ b := by
  induction h with
  | nil => omega
  | step m _ ih => have := sat _ _ _ m; omega
theorem negative_cycle {e : V → V → Int → Prop} {i : V} {b : Int}
    (h : BoundPath e i i b) (neg : b < 0) : ¬∃ x : V → Int, ∀ a d n, e a d n → x a - x d ≤ n := by
  rintro ⟨x,s⟩; have := path_sound h x s; omega
theorem complements (ss : List Bool) : follow ss true = !follow ss false := by
  induction ss with
  | nil => rfl
  | cons s ss ih => cases s <;> simp [follow,ih]
theorem ring (ss : List Bool) :
    (follow ss false = true ∧ ¬∃ b, follow ss b = b) ∨
    (follow ss false = false ∧ ∀ b, follow ss b = b) := by
  have e := complements ss
  cases h : follow ss false <;> simp [h] at e <;> simp [e,h]
/-- A constant at the start of a chain of any length: exactly one assignment to all its members satisfies every rule. -/
theorem anchor_chain (s : Nat → Bool) (fixed : Bool) :
    ∃ x : Nat → Bool, (x 0 = fixed ∧ ∀ n, x (n+1) = if s n then !x n else x n) ∧
      ∀ y : Nat → Bool, (y 0 = fixed ∧ ∀ n, y (n+1) = if s n then !y n else y n) → y = x := by
  let x : Nat → Bool := fun n => Nat.rec fixed (fun n b => if s n then !b else b) n
  refine ⟨x,⟨rfl,fun _ => rfl⟩,fun y ⟨h,k⟩ => funext fun n => ?_⟩
  induction n with
  | zero => exact h
  | succ n ih => rw [k n,ih]
/-- The value at the end of the chain. This is true of every function; the content is in `anchor_chain`. -/
theorem anchor (ss : List Bool) (fixed : Bool) :
    ∃ b, follow ss fixed = b ∧ ∀ c, follow ss fixed = c → c = b := by
  exact ⟨_,rfl,fun _ h => h.symm⟩
theorem least_closed (f : (V → Prop) → V → Prop)
    (mono : ∀ x y, below x y → below (f x) (f y)) :
    (∀ i, f (lower f) i ↔ lower f i) ∧ ∀ y, below (f y) y → below (lower f) y := by
  have lb : ∀ y, below (f y) y → below (lower f) y := fun y h i hi => hi y h
  have u : below (f (lower f)) (lower f) := fun i hi y h => h i (mono _ _ (lb y h) i hi)
  exact ⟨fun i => ⟨u i,lb _ (mono _ _ u) i⟩,lb⟩
end Juris
namespace Juris
theorem rup_spec (db : DB) (v : State) (h : known db v) (trail : List Lit) (hs : List Nat)
    (p : rup db trail hs = true) : ∃ l ∈ trail, v l.1 = l.2 := by
  induction hs generalizing trail with
  | nil => simp [rup] at p
  | cons i is ih =>
    rw [rup] at p
    split at p
    · contradiction
    next c hc =>
      obtain ⟨l,hl,t⟩ := h c (Array.mem_of_getElem? hc)
      by_cases a : l ∈ trail
      · exact ⟨l,a,t⟩
      have m : l ∈ c.filter (fun l => !(trail.contains l)) := by simp [hl,a]
      split at p
      · grind
      next y eq =>
        have e : l = y := by rw [eq] at m; simpa using m
        obtain ⟨r,b,d⟩ := ih _ p
        rcases List.mem_cons.mp b with b|b
        · simp [b,flipLit,←e,t] at d
        · exact ⟨r,b,d⟩
      · contradiction
theorem replay_spec (db : DB) (ss : List ProofStep) (p : replay db ss = true)
    (v : State) (t : known db v) : False := by
  induction ss generalizing db with
  | nil => simp [replay] at p
  | cons z ss ih =>
    rcases z with ⟨c,h⟩
    rw [replay,Bool.and_eq_true,Bool.or_eq_true] at p
    have q := rup_spec db v t c h p.1
    rcases p.2 with k|k
    · simp only [List.isEmpty_iff.mp k,List.not_mem_nil, false_and, exists_false] at q
    · apply ih _ k; intro r b
      rcases Array.mem_push.mp b with b|b
      · exact t _ b
      · exact b.symm ▸ q
theorem from_trace (cs : Clauses) (a : List ProofStep)
    (p : replay cs.toArray a = true) : ¬∃ v, holds cs v := by
  rintro ⟨v,h⟩
  exact replay_spec _ _ p v (fun c b => h c (by simpa using b))
theorem from_state (cs : Clauses) (v : State)
    (p : (cs.all fun c => c.any (fun l => decide (v l.1 = l.2))) = true) : ∃ w, holds cs w := by
  exact ⟨v,by simpa [holds] using p⟩
end Juris
namespace Juris
theorem prefixes_ok (xs : List Int) (n : Int) : balanced n xs = true ↔
    n + xs.sum = 0 ∧ ∀ l r, xs = l ++ r → 0 ≤ n + l.sum := by
  induction xs generalizing n with
  | nil => simp [balanced]; omega
  | cons a xs ih =>
    simp only [balanced, Bool.and_eq_true,decide_eq_true_eq,ih,List.sum_cons,← Int.add_assoc]
    constructor
    · rintro ⟨h,e,p⟩; refine ⟨e,?_⟩; intro l r f
      cases l with
      | nil => simpa
      | cons b bs => simp at f; obtain ⟨rfl,rfl⟩ := f; simpa [Int.add_assoc] using p bs r rfl
    · rintro ⟨e,p⟩; refine ⟨by simpa using p [] (a::xs) rfl,e,?_⟩
      intro l r f; simpa [Int.add_assoc] using p (a::l) r (by simp [f])
theorem balance_spec (xs : List Int) : (!balanced 0 xs) = true ↔
    xs.sum ≠ 0 ∨ ∃ l r, xs = l ++ r ∧ l.sum < 0 := by
  simp [←Bool.not_eq_true,prefixes_ok]; grind
theorem weekday_spec (y m d w : Nat) (ok : w < 7) : decide (ordinal y m d % 7 ≠ w) = true ↔
    ¬∃ weeks, ordinal y m d = 7*weeks+w := by
  rw [decide_eq_true_eq]; apply not_congr
  constructor
  · intro e; exact ⟨ordinal y m d / 7,by omega⟩
  · rintro ⟨k,h⟩; omega
theorem defeat_spec (xs : List (Int × Bool)) :
    ((contenders xs).any fun a => (contenders xs).any fun b => a.2 != b.2) = true ↔
    ∃ a b, top xs a ∧ top xs b ∧ a.2 ≠ b.2 := by
  simp [contenders, top]; grind
theorem touch_spec (p q : Band) : touch p q = true ↔ ∃ x, hit p x ∧ hit q x := by
  rw [touch,decide_eq_true_eq]; unfold hit
  constructor
  · intro h; exact ⟨max p.1 q.1,by omega⟩
  · rintro ⟨x,h⟩; omega
theorem empty_spec (xs : List Band) : (!(xs.all (fun p => xs.all (touch p)))) = true ↔
    ¬∃ x, ∀ p ∈ xs, hit p x := by
  rw [←helly1]; simp [←Bool.not_eq_true,touch_spec]
theorem overlap_spec (xs : List Band) : intersect xs = true ↔
    ¬xs.Pairwise (fun p q => ¬∃ x, hit p x ∧ hit q x) := by
  induction xs with
  | nil => simp [intersect]
  | cons p ps ih => simp only [List.pairwise_cons,intersect,Bool.or_eq_true,List.any_eq_true,ih,touch_spec]; grind
end Juris
namespace Juris
theorem fit_time (lo hi : List Int) (ok : ∀ l ∈ lo, ∀ h ∈ hi, l ≤ h) :
    ∃ t, (∀ l ∈ lo, l ≤ t) ∧ ∀ h ∈ hi, t ≤ h := by
  induction lo with
  | nil =>
    clear ok; induction hi with
    | nil => exact ⟨0,by simp⟩
    | cons h hi ih =>
      obtain ⟨t,_,e⟩ := ih
      exact ⟨min t h,by simp, (fun k m => (List.mem_cons.mp m).elim (by intro; omega) (fun g => Int.le_trans (by omega) (e k g)))⟩
  | cons l lo ih =>
    obtain ⟨t,a,b⟩ := ih (fun k m => ok k (by simp [m]))
    refine ⟨max l t,?_,?_⟩
    · intro k m; rcases List.mem_cons.mp m with rfl | m
      · omega
      · have := a k m; omega
    · intro h m; have := b h m; have := ok l (by simp) h m; omega
theorem remove_time (i : Int) (es : List Edge) : possible es ↔
    noLoop es = true ∧ possible (reduceOne i es) := by
  simp only [noLoop,List.all_eq_true,decide_eq_true_eq,possible,reduceOne,onTime,List.mem_append,
    List.mem_flatMap,List.mem_map,lowers,uppers,rest,List.mem_filter]
  constructor
  · rintro ⟨x,h⟩; constructor
    · intro p m; have := h p m; by_cases e : p.1=p.2.1; rw [e] at this; omega; exact .inl e
    · refine ⟨x,?_⟩; rintro p (⟨m,_⟩|⟨q,⟨m,eq,_⟩,s,⟨n,es',_⟩,rfl⟩)
      · exact h p m
      · simp only [join]; have u := h q m; have v := h s n; rw [eq] at u; rw [es'] at v; omega
  · rintro ⟨ok,x,h⟩
    let lower (p : Edge) := x p.1 - p.2.2
    let upper (p : Edge) := x p.2.1 + p.2.2
    have together : ∀ l ∈ (lowers i es).map lower, ∀ u ∈ (uppers i es).map upper, l ≤ u := by
      simp only [lowers,uppers,List.mem_map,List.mem_filter,decide_eq_true_eq]
      rintro _ ⟨p,m,rfl⟩ _ ⟨q,n,rfl⟩
      have g := h _ (Or.inr ⟨p,m,q,n,rfl⟩); simp only [join] at g; unfold lower upper; omega
    obtain ⟨t,lt,gt⟩ := fit_time _ _ together
    refine ⟨fun a => if a=i then t else x a,?_⟩; intro p m; dsimp; split <;> rename_i a <;> split <;> rename_i b
    · have := ok p m; omega
    · have g := gt (upper p) (List.mem_map.mpr ⟨p,by simp [uppers,m,a,b],rfl⟩); unfold upper at g; omega
    · have g := lt (lower p) (List.mem_map.mpr ⟨p,by simp [lowers,m,a,b],rfl⟩); unfold lower at g; omega
    · exact h p (.inl ⟨m,a,b⟩)
theorem eliminate_all (is : List Int) (es : List Edge)
    (cover : ∀ p ∈ es, p.1 ∈ is ∧ p.2.1 ∈ is) : solveTimes is es = true ↔ possible es := by
  induction is generalizing es with
  | nil =>
    have e : es = [] := by cases es with
      | nil => rfl
      | cons p ps => have := cover p (by simp); simp at this
    subst es; simp [solveTimes,possible]
  | cons i is ih =>
    rw [remove_time i, solveTimes,Bool.and_eq_true,ih]
    intro p h
    have k : ∀ a ∈ es, (a.1 ≠ i → a.1 ∈ is) ∧ (a.2.1 ≠ i → a.2.1 ∈ is) := by
      intro a m; obtain ⟨l,r⟩ := cover a m; simp only [List.mem_cons] at l r; grind
    simp only [reduceOne,rest,lowers,uppers,List.mem_append,List.mem_filter,List.mem_flatMap,List.mem_map,decide_eq_true_eq] at h
    rcases h with ⟨m,a,b⟩|⟨q,⟨m,_,a⟩,s,⟨n,_,b⟩,rfl⟩
    · exact ⟨(k p m).1 a,(k p m).2 b⟩
    · exact ⟨(k q m).1 a,(k s n).2 b⟩
theorem diff_spec (es : List Edge) :
    (!solveTimes (es.flatMap (fun p => [p.1,p.2.1])) es) = true ↔ ¬possible es := by
  rw [Bool.not_eq_true',←Bool.not_eq_true,eliminate_all]
  intro p h; simp only [List.mem_flatMap]; exact ⟨⟨p,h,by simp⟩,p,h,by simp⟩
end Juris
namespace Juris
variable {A : Type} [DecidableEq A]
theorem absent_spec (a : A) (xs : List A) : absent a xs = true ↔ ¬ ∃ b ∈ xs, b = a := by
  simp [absent]
theorem omitted_spec (held required : List A) : omitted held required = true ↔
    ∃ a, a ∈ required ∧ a ∉ held := by simp [omitted,absent]
theorem lists_spec (left right : List A) : listsDiffer left right = true ↔
    ¬∀ a, a ∈ left ↔ a ∈ right := by
  simp only [listsDiffer,Bool.or_eq_true,omitted_spec]; grind
theorem ages_spec (a b : Nat) : listsDiffer [a] [b] = true ↔
    ¬∀ age : Nat, a ≤ age ↔ b ≤ age := by
  rw [lists_spec]; simp only [List.mem_singleton]
  apply not_congr; constructor
  · intro e; have := (e a).mp rfl; simp [this]
  · intro e x; have := (e a).mp (by omega); have := (e b).mpr (by omega); omega
theorem limit_spec (permission ceiling : Int) : decide (ceiling < permission) = true ↔
    ∃ x, x ≤ permission ∧ ceiling < x := by
  rw [decide_eq_true_eq]; constructor
  · intro e; exact ⟨permission,by omega,e⟩
  · rintro ⟨x,l,h⟩; omega
theorem floor_spec (permission minimum : Int) : decide (permission < minimum) = true ↔
    ∃ x, permission ≤ x ∧ x < minimum := by
  rw [decide_eq_true_eq]; constructor
  · intro e; exact ⟨permission,by omega,e⟩
  · rintro ⟨x,l,h⟩; omega
theorem out_spec (t a b : Int) : decide (t < a ∨ t > b) = true ↔ ¬ (a ≤ t ∧ t ≤ b) := by
  rw [decide_eq_true_eq]; omega
theorem void_spec (n : Nat) : decide (n = 0) = true ↔ ¬ ∃ i : Nat, i < n := by
  rw [decide_eq_true_eq]; constructor
  · rintro h ⟨i,l⟩; omega
  · intro h; apply Classical.byContradiction; intro hn; exact h ⟨0,by omega⟩
theorem year_spec (digits : List Nat) : decide (digits.length ≠ 4) = true ↔
    ¬∃ a b c d, digits = [a,b,c,d] := by
  rw [decide_eq_true_eq]; apply not_congr
  constructor
  · rcases digits with _|⟨a,_|⟨b,_|⟨c,_|⟨d,_|tail⟩⟩⟩⟩ <;> simp
  · rintro ⟨a,b,c,d,rfl⟩; rfl
theorem tally_spec (n : Int) (xs : List Int) : tally n xs = n + xs.sum := by
  induction xs generalizing n with
  | nil => simp [tally]
  | cons x xs ih =>
    change tally (n + x) xs = _
    rw [ih,List.sum_cons,Int.add_assoc]
theorem sum_spec (total : Int) (items : List Int) : decide (tally 0 items ≠ total) = true ↔
    total ≠ items.sum := by simp [tally_spec,ne_comm]
theorem accrues_pow (p i d : Int) (n : Nat) : accrues p i d n = (p*i^n,d^n) := by
  induction n with
  | zero => simp [accrues]
  | succ n ih => simp [accrues,ih,Int.pow_succ,Int.mul_assoc]
theorem product_spec (p i d : Int) (n : Nat) (t : Int) : decide (p*i^n ≠ t*d^n) = true ↔
    ¬∃ a b, accrues p i d n = (a,b) ∧ a = t*b := by simp [accrues_pow]
theorem neither_spec (a b : Nat) : decide (a+b = 0) = true ↔ a = 0 ∧ b = 0 := by
  rw [decide_eq_true_eq]; omega
theorem both_spec (a b : Nat) : decide ([a,b].all (· == 1) = true) = true ↔ a = 1 ∧ b = 1 := by
  simp
end Juris
namespace Juris
variable {a b i j k : Int} {es : Links}
theorem chain (p : Walk es i j) (q : Walk es j k) : Walk es i k := by
  induction p with
  | stay => exact q
  | more h _ ih => exact .more h (ih q)
theorem extend (p : Walk es i j) : Walk ((a,b)::es) i j := by
  induction p with
  | stay => exact .stay _
  | more h _ ih => exact .more (by simp [h]) ih
theorem bypass : Walk ((a,b)::es) i j ↔ Walk es i j ∨ Walk es i a ∧ Walk es b j := by
  constructor
  · intro p
    induction p with
    | stay => exact .inl (.stay _)
    | @more i k j h _ ih =>
      rcases List.mem_cons.mp h with e|e
      · obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
        exact .inr ⟨.stay _,ih.elim id And.right⟩
      · exact ih.elim (fun w => .inl (.more e w)) (fun s => .inr ⟨.more e s.1,s.2⟩)
  · rintro (p|⟨p,q⟩)
    · exact extend p
    · exact chain (extend p) (.more (by simp) (extend q))
theorem conn_spec (es : Links) (i j : Int) : conn es i j = true ↔ Walk es i j := by
  induction es generalizing i j with
  | nil =>
    simp only [conn,decide_eq_true_eq]
    constructor
    · rintro rfl; exact .stay _
    · intro p; cases p with
      | stay => rfl
      | more h _ => simp at h
  | cons e es ih => cases e; simp only [conn,Bool.or_eq_true,Bool.and_eq_true,ih,bypass]
theorem reach_spec (i j : Int) (es : Links) : (!conn es i j) = true ↔ ¬Walk es i j := by
  simp [←Bool.not_eq_true,conn_spec]
theorem cycle_spec (es : Links) : (es.any (fun p => conn es p.2 p.1)) = true ↔
    ∃ i j, (i,j) ∈ es ∧ Walk es j i := by
  simp [conn_spec]
theorem cut_spec (es : Links) (i j : Int) : ¬Walk es i j ↔
    ∃ side : Int → Prop, side i ∧ ¬side j ∧ ∀ a b, (a,b) ∈ es → side a → side b := by
  constructor
  · intro h; exact ⟨Walk es i,.stay i,h,fun a b e p => chain p (.more e (.stay b))⟩
  · rintro ⟨s,u,v,m⟩ p; apply v; clear v
    induction p with
    | stay => exact u
    | more h _ ih => exact ih (m _ _ h u)
end Juris
namespace Juris
theorem path_yes (es : Links) (i j : Int) (ks : List Nat)
    (h : steps es.toArray j i ks = true) : Walk es i j := by
  induction ks generalizing i with
  | nil => obtain rfl : i=j := by simpa [steps] using h
           exact .stay _
  | cons k ks ih =>
    rw [steps] at h
    split at h
    · contradiction
    next a b e =>
      have m := Array.mem_of_getElem? e
      simp only [Bool.and_eq_true,decide_eq_true_eq] at h; obtain ⟨rfl,g⟩ := h
      exact .more (b:=b) (by simpa using m) (ih _ g)
theorem loop_yes (es : Links) (i j : Int) (ks : List Nat)
    (h : steps es.toArray i j ks = true) (m : (i,j) ∈ es) :
    ∃ a b, (a,b) ∈ es ∧ Walk es b a := ⟨i,j,m,path_yes _ _ _ _ h⟩
theorem loop_no (es : Links) (r : Int → Int)
    (h : (es.all (fun e => decide (r e.1 < r e.2))) = true) :
    ¬∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  simp only [List.all_eq_true,decide_eq_true_eq] at h
  have mono {i j : Int} (p : Walk es i j) : r i ≤ r j := by
    induction p with
    | stay => exact Int.le_refl _
    | more m _ w => exact Int.le_trans (Int.le_of_lt (h _ m)) w
  rintro ⟨a,b,m,p⟩
  exact Int.not_lt_of_ge (mono p) (h _ m)
theorem path_no (es : Links) (i j : Int) (s : Int → Bool)
    (h : s i && !s j && es.all (fun e => !s e.1 || s e.2)) : ¬Walk es i j := by
  simp only [Bool.and_eq_true,Bool.not_eq_true',List.all_eq_true,Bool.or_eq_true] at h
  apply (cut_spec es i j).mpr
  exact ⟨fun a => s a, h.1.1,by simp [h.1.2],fun a b e p => (h.2 _ e).resolve_left (by simp [p])⟩
theorem sum_negative (es : List Edge) (x : Times) (sat : ∀ p ∈ es, onTime x p)
    (i j z : Int) (ks : List Nat) (h : addCost es.toArray j i z ks = true) :
    x i - x j + z < 0 := by
  induction ks generalizing i z with
  | nil => simp [addCost] at h; rw [h.1]; omega
  | cons k ks ih =>
    rw [addCost] at h
    split at h
    · contradiction
    next a b c e =>
      have m := Array.mem_of_getElem? e
      have t := sat (a,b,c) (by simpa using m)
      simp only [onTime] at t
      simp only [Bool.and_eq_true,decide_eq_true_eq] at h; obtain ⟨rfl,g⟩ := h
      have := ih _ _ g; omega
theorem time_no (es : List Edge) (i : Int) (path : List Nat)
    (p : addCost es.toArray i i 0 path = true) : ¬possible es := by
  rintro ⟨x,h⟩; have := sum_negative es x h i i 0 path p; omega
theorem time_yes (es : List Edge) (x : Times)
    (p : (es.all (fun e => decide (x e.1 - x e.2.1 ≤ e.2.2))) = true) : possible es :=
  ⟨x,by simpa [onTime] using p⟩
end Juris

/-! Controls: each decision procedure refuses a neighbouring input. -/
example : Juris.unsat [[(0,true)],[(0,false)]] = true ∧ Juris.unsat [[(0,true)],[(1,false)]] = false := by decide
example : Juris.conn [(1,2),(2,3)] 1 3 = true ∧ Juris.conn [(1,2),(2,3)] 3 1 = false := by decide
example : Juris.jumps [1,3] = true ∧ Juris.jumps [1,2,3] = false := by decide
example : Juris.badDate 1900 2 29 = true ∧ Juris.badDate 2000 2 29 = false := by decide
example : Juris.balanced 0 [1,-1] = true ∧ Juris.balanced 0 [-1,1] = false := by decide
example : Juris.touch (1,3) (3,4) = true ∧ Juris.touch (1,2) (3,4) = false := by decide
