import CaseRelay
import CaseBirth
import Drop39
import Queue
import orders.Reason
import orders.Link
import roots.End
import sharing.Bridge
import substance.Transitions
import Apply40
import Bridges

/-! glc-prov: method. For results proved elsewhere in one direction: the exact form where there is one, and
otherwise a small example in which the converse fails, or in which the result fails once a hypothesis is dropped.
Nothing here is about a law. -/

namespace Shared

/-- `sound` and `earliest` as one exact statement: the search returns the first separating year and nothing else. -/
theorem pick_iff (a b : Side) (x : Int) :
    pick a b = some x ↔ separates a b a.key x ∧ ∀ y, separates a b a.key y → x ≤ y := by
  constructor
  · intro h; refine ⟨sound h,fun y s => ?_⟩
    obtain ⟨e,l⟩ := earliest s; rw [h] at e; cases e; exact l
  · rintro ⟨s,m⟩
    obtain ⟨e,l⟩ := earliest s
    have g := m _ (sound e)
    rw [e]; congr 1; omega

/-- Two tests of the same act, one asking 18 completed years and one 21, first differ for a birth in 1984. -/
theorem earliest_at : let a : Side := ⟨1,1900,2100,2004,true,18⟩; let b : Side := ⟨1,1900,2100,2004,true,21⟩
    pick a b = some 1984 ∧ separates a b 1 1984 := by
  refine ⟨by decide,?_⟩; exact sound (a := ⟨1,1900,2100,2004,true,18⟩) (b := ⟨1,1900,2100,2004,true,21⟩) (by decide)
end Shared

namespace Boundary
open Juris

/-- The premises of the five edge results are met: `gapEdge`, `commonEdge` and `fastPair` on two ranges that leave a day out,
`february` in a leap year, `repeat400` across four centuries. -/
theorem premises : (gapTest (1,9) [(1,3),(5,9)] = true ∧ touch (1,3) (5,9) = false) ∧ badDate 2024 2 29 = false ∧
    ordinal (1624+400) 2 29 = ordinal 1624 2 29 + 146097 :=
  ⟨⟨(gapEdge 1 3 5 9 (by decide) (by decide)).mpr (by decide),
    Bool.eq_false_iff.mpr (mt (commonEdge 1 3 5 9 (by decide) (by decide) (by decide)).mp (by decide))⟩,
    (february 2024 (by decide) (by decide)).mpr (by decide),repeat400 1624 2 29 (by decide)⟩

theorem fast_at : (gapTest (1,9) [(1,3),(4,9)] || touch (1,3) (4,9)) = false :=
  Bool.eq_false_iff.mpr (mt (fastPair 1 3 4 9 (by decide) (by decide) (by decide)).mp (by decide))
end Boundary

namespace Transition
open Juris

/-- The converse of `only`: the values seen along a line of signs are exactly those computed. -/
theorem agrees_iff (ss : List Bool) (v : Bool) (xs : List Bool) : Agrees ss v xs ↔ xs = chain ss v := by
  refine ⟨only,?_⟩
  rintro rfl; obtain ⟨t,e,p⟩ := line ss v; rw [e]; exact p

theorem elapsed_month {y m d n : Nat} (p : Elapsed y m d n) : m ≤ 12 ∧ d ≤ monthDays y m := by
  induction p with
  | epoch => exact ⟨by decide,by decide⟩
  | day p h ih => exact ⟨ih.1,h⟩
  | month p h ih => exact ⟨h,daysPos _ _⟩
  | year p ih => exact ⟨by decide,daysPos _ _⟩

/-- `dayProof` with the hypothesis moved into the statement and no last year: counting forward from 1 January of
year 1 reaches a date exactly when it is a date of the calendar, and the count is its ordinal. -/
theorem elapsed_iff (y m d n : Nat) : Elapsed y m d n ↔
    0 < y ∧ 0 < m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m ∧ ordinal y m d = n := by
  constructor
  · intro p; obtain ⟨a,b,c,e⟩ := elapsedOrdinal p; obtain ⟨f,g⟩ := elapsed_month p
    exact ⟨a,b,f,c,g,e⟩
  · rintro ⟨a,b,c,d,e,f⟩
    obtain ⟨r,p⟩ := inMonth (firstOf (yearStart y a) m b c) _ d e
    rw [← f,(elapsedOrdinal p).2.2.2]; exact p

/-- `week` needs a real date: 0 January is counted by no walk, while its ordinal has a weekday. -/
theorem week_date_needed : ¬ (decide (ordinal 1 1 0 % 7 ≠ ordinal 1 1 0 % 7) = true ↔
    ¬ ∃ k, Elapsed 1 1 0 (7*k + ordinal 1 1 0 % 7)) := by
  intro h
  have : ¬ ∃ k, Elapsed 1 1 0 (7*k + ordinal 1 1 0 % 7) := by
    rintro ⟨k,p⟩; have := (elapsedOrdinal p).2.2.1; omega
  simpa using h.mpr this

/-- `week` needs a weekday below 7: for 7 the remainder never matches, though the count can be a multiple of 7. -/
theorem week_index_needed : ¬ (decide (ordinal 1 1 8 % 7 ≠ 7) = true ↔ ¬ ∃ k, Elapsed 1 1 8 (7*k+7)) := by
  intro h
  exact h.mp (by decide) ⟨0,(elapsed_iff ..).mpr (by decide)⟩
end Transition

namespace StreamQ
/-- `certify` with its converse: the recorded answer states the truth exactly when it is the computed answer. -/
theorem polarity_iff {b v : Bool} {P : Prop} (equiv : b = true ↔ P) : polarity v P ↔ b = v := by
  cases v <;> simp [polarity,← equiv]
end StreamQ

namespace Macro

/-- Links from 0 to 1 pass through 2 under heading 0 and through 3 under heading 1; all other links are doubled. -/
def weak (x y : Fin 4) (c : Nat) : Prop :=
  if x = 0 ∧ y = 1 then False else
  if x = 0 ∧ y = 2 ∨ x = 2 ∧ y = 1 then c = 0 else
  if x = 0 ∧ y = 3 ∨ x = 3 ∧ y = 1 then c = 1 else c = 2 ∨ c = 3

/-- The converse of `robust_criterion` fails: every single deletion leaves a route, with no lasting route. -/
theorem robust_not_needed : Criterion [0,1,2,3] weak 1 0 ∧ ¬ Robust [0,1,2,3] weak 1 0 := by
  have link (X : List Nat) (x y : Fin 4) (c : Nat) (ne : x ≠ y) (h : weak x y c) (n : c ∉ X) : Link weak X x y :=
    ⟨ne,c,h,n⟩
  constructor
  · intro X small x mx y my ne
    have two (P : Nat → Prop) (a b : Nat) (n : a ≠ b) (p : P a) (q : P b) : ∃ c, P c ∧ c ∉ X := by
      match X, small with
      | [], _ => exact ⟨a,p,by simp⟩
      | [z], _ =>
        by_cases e : a = z
        · exact ⟨b,q,by simp; omega⟩
        · exact ⟨a,p,by simpa using e⟩
    have dbl (u v : Fin 4) (n : u ≠ v) (h : ∀ c, weak u v c ↔ c = 2 ∨ c = 3) : Link weak X u v := by
      obtain ⟨c,p,q⟩ := two (weak u v) 2 3 (by decide) ((h 2).mpr (by simp)) ((h 3).mpr (by simp))
      exact ⟨n,c,p,q⟩
    have l23 : Link weak X 2 3 := dbl 2 3 (by decide) (by intro c; simp [weak])
    have l32 : Link weak X 3 2 := dbl 3 2 (by decide) (by intro c; simp [weak])
    have all : ∀ z : Fin 4, z ∈ [0,1,2,3] := by decide
    have via (u v z : Fin 4) (p : Link weak X u z) (q : Link weak X z v) :
        Many 0 (Via [0,1,2,3] (Link weak X) u v) :=
      ⟨[z],by simp,by simp,fun w hw => by rw [List.mem_singleton] at hw; subst hw; exact ⟨all w,p,q⟩⟩
    have pick : (0:Nat) ∉ X ∨ (1:Nat) ∉ X := by
      match X, small with
      | [], _ => simp
      | [z], _ => simp; omega
    rcases pick with p | p
    · have a : Link weak X 0 2 := link X 0 2 0 (by decide) (by simp [weak]) p
      have b : Link weak X 2 1 := link X 2 1 0 (by decide) (by simp [weak]) p
      match x, y with
      | 0,1 => exact .inr (via _ _ 2 a b)
      | 0,2 => exact .inl a
      | 2,1 => exact .inl b
      | 0,3 => exact .inr (via _ _ 2 a l23)
      | 3,1 => exact .inr (via _ _ 2 l32 b)
      | 2,3 => exact .inl l23
      | 3,2 => exact .inl l32
      | 1,0 | 1,2 | 1,3 | 2,0 | 3,0 => exact .inl (dbl _ _ (by decide) (by intro c; simp [weak]))
      | 0,0 | 1,1 | 2,2 | 3,3 => exact absurd rfl ne
    · have a : Link weak X 0 3 := link X 0 3 1 (by decide) (by simp [weak]) p
      have b : Link weak X 3 1 := link X 3 1 1 (by decide) (by simp [weak]) p
      match x, y with
      | 0,1 => exact .inr (via _ _ 3 a b)
      | 0,3 => exact .inl a
      | 3,1 => exact .inl b
      | 0,2 => exact .inr (via _ _ 3 a l32)
      | 2,1 => exact .inr (via _ _ 3 l23 b)
      | 2,3 => exact .inl l23
      | 3,2 => exact .inl l32
      | 1,0 | 1,2 | 1,3 | 2,0 | 3,0 => exact .inl (dbl _ _ (by decide) (by intro c; simp [weak]))
      | 0,0 | 1,1 | 2,2 | 3,3 => exact absurd rfl ne
  · intro h
    have one (c0 : Nat) : ¬ Many 1 (fun c : Nat => c = c0) := by
      rintro ⟨l,nd,gt,ok⟩
      match l, gt with
      | a::b::t, _ =>
        have p := ok a (by simp); have q := ok b (by simp)
        simp [p,q] at nd
    rcases h 0 (by simp) 1 (by simp) (by decide) with s | ⟨l,_,gt,ok⟩
    · obtain ⟨_,l,_,gt,ok⟩ := s
      match l, gt with
      | a::t, _ => exact absurd (ok a (by simp)) (by simp [weak])
    · match l, gt with
      | z::t, _ =>
        obtain ⟨_,p,q⟩ := ok z (by simp)
        match z with
        | 0 => exact p.1 rfl
        | 1 => exact q.1 rfl
        | 2 => exact one 0 ((show weak 0 2 = fun c => c = 0 by funext c; simp [weak]) ▸ p.2)
        | 3 => exact one 1 ((show weak 0 3 = fun c => c = 1 by funext c; simp [weak]) ▸ p.2)

/-- So the bound of `relay_bound` can hold where its premise does not. -/
theorem relay_not_needed : TwoSteps [0,1,2,3] weak 1 0 ∧ ¬ Robust [0,1,2,3] weak 1 0 :=
  ⟨criterion_suffices _ _ _ _ robust_not_needed.1,robust_not_needed.2⟩
end Macro

namespace Repair39
/-- The same example for the copy of these definitions in `Drop39`. -/
theorem robust_not_needed : Criterion [0,1,2,3] Macro.weak 1 0 ∧ TwoSteps [0,1,2,3] Macro.weak 1 0 ∧
    ¬ Robust [0,1,2,3] Macro.weak 1 0 :=
  ⟨Macro.robust_not_needed.1,Macro.relay_not_needed.1,Macro.robust_not_needed.2⟩
end Repair39

/-- The converse of `insured` fails: the right total can come from the wrong holder. -/
theorem insured_no_converse : ∃ (p b : Law) (x y : Prop), ((x ∨ y) ↔ (p.alone ∨ b.alone)) ∧ ¬ fits p b x y :=
  ⟨⟨True,True,id⟩,⟨False,False,id⟩,False,True,by simp,by simp [fits]⟩

namespace Slice40
open Juris

/-- `localize` has no converse: the clauses named by a proof can already conflict while the proof is unfinished. -/
theorem localize_no_converse :
    (∀ v : State, ∃ i ∈ refs [([((0:Nat),true)],[0])], ∃ c, (#[[]] : DB)[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2) ∧
    replay #[[]] [([((0:Nat),true)],[0])] = false :=
  ⟨fun _ => ⟨0,by simp [refs],[],by simp,by simp⟩,by decide⟩

/-- `transport` has no converse: two different databases can give the same result. -/
theorem transport_no_converse : replay #[] [] = replay #[[]] [] ∧ ¬ agree (refs []) #[] #[[]] :=
  ⟨rfl,by simp [agree]⟩
end Slice40

namespace Priority
variable {V : Type} {g : Graph V}

/-- `exact` with its converse. -/
theorem exact_iff (h : Direct g) (x : Val V) : Agrees g x ↔ x = killed g :=
  ⟨exact h,fun e => e ▸ shortcut.mpr h⟩

/-- `exact` needs `Direct`: in the chain of three the last rule is reinstated. -/
theorem direct_needed : Agrees three (round three 4) ∧ round three 4 ≠ killed three := by
  refine ⟨(stop three 2 restored.2.2).1,fun e => ?_⟩
  have := congrFun e 2; rw [restored.1,restored.2.1] at this; contradiction

/-- `stitch` with its converse: the joined answer agrees exactly when each part does. -/
theorem stitch_iff {s : V → Bool} (c : closed g s) {x y : Val V}
    (boundary : ∀ v, s v = false → ∀ u ∈ g v, s u = true → x u = y u) :
    Agrees g (fun v => if s v then x v else y v) ↔ ValidOn g x s ∧ ValidOn g y (fun i => !s i) := by
  refine ⟨fun h => ⟨fun v k => ?_,fun v k => ?_⟩,fun ⟨a,b⟩ => stitch c a b boundary⟩
  · have := h v; simp only [k,ite_true] at this; rw [this]
    exact ⟨fun q u m => by simpa [c v k u m] using q u m,fun q u m => by simpa [c v k u m] using q u m⟩
  · have k : s v = false := by simpa using k
    have := h v; simp only [k,Bool.false_eq_true,ite_false] at this; rw [this]
    have t (u : V) (m : u ∈ g v) : (if s u then x u else y u) = y u := by
      split
      · exact boundary v k u m (by assumption)
      · rfl
    exact ⟨fun q u m => by rw [← t u m]; exact q u m,fun q u m => by rw [t u m]; exact q u m⟩

/-- Two rules that displace each other. -/
def pair : Graph Bool := fun v => [!v]

theorem pair_round (n : Nat) : round pair (2*n) = (fun _ => false) ∧ round pair (2*n+1) = (fun _ => true) := by
  induction n with
  | zero => exact ⟨rfl,by funext v; simp [round,step,pair]⟩
  | succ n ih =>
    have a : round pair (2*(n+1)) = fun _ => false := by
      rw [show 2*(n+1) = 2*n+1+1 by omega,round,ih.2]; funext v; simp [step,pair]
    exact ⟨a,by rw [round,a]; funext v; simp [step,pair]⟩

/-- `sandwich` has no converse: both rules winning lies between all bounds and is not a consistent answer. -/
theorem sandwich_no_converse :
    (∀ n, Below (round pair (2*n)) (fun _ => true) ∧ Below (fun _ => true) (round pair (2*n+1))) ∧
    ¬ Agrees pair (fun _ => true) := by
  refine ⟨fun n => ?_,fun h => ?_⟩
  · rw [(pair_round n).1,(pair_round n).2]; exact ⟨fun _ _ => rfl,fun _ _ => rfl⟩
  · have := (h true).mp rfl false (by simp [pair]); contradiction

/-- `enough` and `bounded` need a ranking: on two rules that displace each other the rounds never settle. -/
theorem ranked_needed : ∀ n, round pair (2*n) ≠ round pair (2*n+1) ∧ ¬ Agrees pair (round pair (2*n)) := by
  intro n; rw [(pair_round n).1,(pair_round n).2]
  refine ⟨fun e => by simpa using congrFun e true,fun h => ?_⟩
  have := (h true).mpr (by simp); contradiction

/-- `bounded` needs the bound on ranks: no round at all does not settle even one free rule. -/
theorem cap_needed : Ranked (fun _ : Unit => []) (fun _ => 0) ∧
    ¬ Agrees (fun _ : Unit => []) (round (fun _ : Unit => []) (2*0)) := by
  refine ⟨fun _ _ m => by simp at m,fun h => ?_⟩
  have := (h ()).mpr (by simp); contradiction

/-- `reverses` and `monotoneTwo` have no converse: with no rule displaced, every step gives the same answer. -/
theorem below_no_converse : let g : Graph Unit := fun _ => []
    let x : Val Unit := fun _ => true; let y : Val Unit := fun _ => false
    Below (step g y) (step g x) ∧ Below (step g (step g x)) (step g (step g y)) ∧ ¬ Below x y := by
  refine ⟨fun _ _ => by simp [step],fun _ _ => by simp [step],fun h => ?_⟩
  have := h () rfl; contradiction

/-- `rankedReason` has no converse: a losing rule may displace itself and still have a grounded reason to lose. -/
theorem reason_not_ranked : ∃ (g : Graph Bool) (x : Val Bool) (r : Bool → Nat),
    Reason g x r ∧ ∀ q, ¬ Ranked g q :=
  ⟨fun v => if v then [] else [true,false],id,fun v => if v then 0 else 1,
    fun v => by cases v <;> simp,fun q h => by have := h false false (by simp); omega⟩

/-- `commonWitness` as an exact statement about the one event. -/
theorem common_iff {L : List Juris.Provision} {r : Juris.Reading} {e : Juris.Event} (s : Slice L r e V)
    (d : Direct s.g) {x : Val V} (a : Agrees s.g x) :
    mixed s x ↔ ∃ p q, Juris.active L r p e ∧ Juris.active L r q e ∧ p.effect ≠ q.effect := by
  rw [Priority.exact d a]; exact sliceConflict s

/-- `atTop` under a weaker hypothesis: it is enough that the rules with nothing against them are those with the top
score. The scores need not describe any other edge, and need not be bounded by the top. -/
theorem atTop_any {L : List Juris.Provision} {r : Juris.Reading} {e : Juris.Event} (s : Slice L r e V)
    (score : V → Int) (top : V) (h : ∀ v, s.g v = [] ↔ score v = score top) :
    (∃ i j, score i = score top ∧ score j = score top ∧ (s.p i).effect ≠ (s.p j).effect) ↔
    ∃ p q, Juris.active L r p e ∧ Juris.active L r q e ∧ p.effect ≠ q.effect := by
  rw [← sliceConflict s]; simp only [mixed,killed,List.isEmpty_iff,h]

/-- The hypotheses of `atTop` and `commonWitness` are met: two rules on one event, neither above the other, with opposite
effects. Both results then give the conflict. -/
theorem slice_at : ∃ (L : List Juris.Provision) (r : Juris.Reading) (e : Juris.Event) (s : Slice L r e Bool),
    Direct s.g ∧ Agrees s.g (fun _ => true) ∧ mixed s (fun _ => true) ∧ Juris.collision L r ∧
    (∀ u v : Bool, u ∈ s.g v ↔ (0:Int) < 0) := by
  let p (b : Bool) : Juris.Provision := ⟨0,0,0,9,fun _ => True,fun _ => True,b,[],[],[]⟩
  let r : Juris.Reading := ⟨fun _ _ _ => True,fun _ _ => True,fun _ _ => True,fun _ _ _ _ => False,fun _ _ => False,fun _ => True⟩
  let e : Juris.Event := ⟨0,0,0,0,5,0,0⟩
  let s : Slice [p true,p false] r e Bool := ⟨p,fun _ => [],fun t => by
      constructor
      · rintro ⟨m,_⟩; simp only [List.mem_cons,List.not_mem_nil,or_false] at m
        rcases m with rfl|rfl <;> exact ⟨_,rfl⟩
      · rintro ⟨b,rfl⟩; exact ⟨by cases b <;> simp,by simp [Juris.raw,p,r,e]⟩,by simp [r]⟩
  have d : Direct s.g := fun _ h => absurd rfl h
  have a : Agrees s.g (fun _ => true) := by intro v; simp [s]
  have m : mixed s (fun _ => true) := ⟨true,false,rfl,rfl,by simp [s,p]⟩
  exact ⟨_,r,e,s,d,a,m,commonWitness s d a m,by simp [s]⟩
end Priority

namespace Dependency
variable {V : Type} {b : Book V} {i : V} {d : Bool}

/-- `det` as an exact statement. -/
theorem ends_iff (p : Ends b i d) (t : Bool) : Ends b i t ↔ t = d :=
  ⟨fun q => (det p q).symm,fun e => e ▸ p⟩

/-- `pinned` with its converse: in a book with some model, a clause has the same value in all models exactly when
its line of references ends in a constant. -/
theorem pinned_iff (some_model : ∃ v, model b v) : Ends b i d ↔ ∀ v, model b v → v i = d := by
  classical
  refine ⟨fun p v m => pinned p m,fun h => ?_⟩
  obtain ⟨v,m⟩ := some_model
  let f (j : V) := ¬ ∃ d, Ends b j d
  have base : ∀ j d, b j = .inl d → ¬ f j := fun j d e n => n ⟨d,.base e⟩
  have link : ∀ j k s, b j = .inr (k,s) → (f j ↔ f k) := by
    intro j k s e; refine not_congr ⟨?_,fun ⟨t,q⟩ => ⟨_,.step e q⟩⟩
    rintro ⟨t,q⟩; cases q with
    | base g => simp [e] at g
    | step g q => rw [e] at g; cases Sum.inr.inj g; exact ⟨_,q⟩
  by_cases k : f i
  · let w j := if f j then !(v j) else v j
    have mw : model b w := by
      intro j; have e := m j; unfold rhs at e ⊢
      cases a : b j with
      | inl d => simp [w,base j d a]; simpa [a] using e
      | inr z =>
        obtain ⟨l,s⟩ := z
        have r : v j = copy s (v l) := by simpa [a] using e
        by_cases p : f l <;> cases s <;> simp [w,link j l _ a,p,r,copy]
    have p := h v m; have q := h w mw; simp [w,k,p] at q
  · obtain ⟨t,q⟩ := Classical.not_not.mp k
    have := pinned q m; rw [h v m] at this; exact this ▸ q

/-- `pinned_iff` needs a model: a clause that denies itself has none, so every value holds in all of them. -/
theorem model_needed : (∀ v, model (fun _ : Unit => .inr ((),true)) v → v () = true) ∧
    ¬ Ends (fun _ : Unit => .inr ((),true)) () true := by
  have none (v) : ¬ model (fun _ : Unit => .inr ((),true)) v := by
    intro h; have := h (); simp [rhs,copy] at this
  refine ⟨fun v h => absurd h (none v),fun p => ?_⟩
  suffices k : ∀ {i d}, ¬ Ends (fun _ : Unit => .inr ((),true)) i d from k p
  intro i d p; induction p with
  | base e => simp at e
  | step _ _ ih => exact ih
end Dependency
