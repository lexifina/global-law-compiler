import Juris
import Bridges
import CaseKit
import CaseSeats
import arrows.Bounds
import roots.End
import ladder.Check
import orders.Layers
import stages.Choice
import substance.Transitions

/-! glc-prov: method. Controls: each entry drops or weakens one hypothesis of a theorem and refutes what is left,
so the hypothesis is needed. A changed definition or statement that made one of them superfluous would break this file. -/

namespace Needed
open Juris

/-! Ranges (`Bridges`) -/
theorem gapEdge_first : ¬∀ a b c d : Int, c-1 ≤ d → (gapTest (a,d) [(a,b),(c,d)] = true ↔ b+1 < c) :=
  fun h => absurd (h 5 0 3 3 (by decide)) (by decide)
theorem gapEdge_second : ¬∀ a b c d : Int, a ≤ b+1 → (gapTest (a,d) [(a,b),(c,d)] = true ↔ b+1 < c) :=
  fun h => absurd (h 0 0 5 0 (by decide)) (by decide)
theorem commonEdge_first : ¬∀ a b c d : Int, c ≤ d → a ≤ d → (touch (a,b) (c,d) = true ↔ c ≤ b) :=
  fun h => absurd (h 5 0 0 9 (by decide) (by decide)) (by decide)
theorem commonEdge_second : ¬∀ a b c d : Int, a ≤ b → a ≤ d → (touch (a,b) (c,d) = true ↔ c ≤ b) :=
  fun h => absurd (h 0 5 3 0 (by decide) (by decide)) (by decide)
theorem commonEdge_order : ¬∀ a b c d : Int, a ≤ b → c ≤ d → (touch (a,b) (c,d) = true ↔ c ≤ b) :=
  fun h => absurd (h 5 6 0 1 (by decide) (by decide)) (by decide)
theorem fastPair_first : ¬∀ a b c d : Int, c ≤ d → a ≤ d →
    ((gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔ b+1 ≠ c) :=
  fun h => absurd (h 0 (-2) 0 0 (by decide) (by decide)) (by decide)
theorem fastPair_second : ¬∀ a b c d : Int, a ≤ b → a ≤ d →
    ((gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔ b+1 ≠ c) :=
  fun h => absurd (h 0 0 5 0 (by decide) (by decide)) (by decide)
theorem fastPair_order : ¬∀ a b c d : Int, a ≤ b → c ≤ d →
    ((gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔ b+1 ≠ c) :=
  fun h => absurd (h 5 6 0 1 (by decide) (by decide)) (by decide)

/-! Dates -/
theorem february_low : ¬∀ y, y ≤ 9999 → (badDate y 2 29 = false ↔ y%4 = 0 ∧ (y%100 ≠ 0 ∨ y%400 = 0)) :=
  fun h => absurd (h 0 (by decide)) (by decide)
theorem february_high : ¬∀ y, 0 < y → (badDate y 2 29 = false ↔ y%4 = 0 ∧ (y%100 ≠ 0 ∨ y%400 = 0)) :=
  fun h => absurd (h 10000 (by decide)) (by decide)
theorem repeat400_first : ¬∀ y m d, ordinal (y+400) m d = ordinal y m d + 146097 :=
  fun h => absurd (h 0 1 1) (by decide)
theorem weekday_small : ¬∀ y m d w : Nat, decide (ordinal y m d % 7 ≠ w) = true ↔ ¬∃ weeks, ordinal y m d = 7*weeks+w :=
  fun h => (h 1 1 8 7).mp (by decide) ⟨0,by decide⟩
theorem boundaries_low : ¬∀ y m, m ≤ 12 → start y (m+1) = start y m + lengthOf y m :=
  fun h => absurd (h 1 0 (by decide)) (by decide)
theorem boundaries_high : ¬∀ y m, 1 ≤ m → start y (m+1) = start y m + lengthOf y m :=
  fun h => absurd (h 1 13 (by decide)) (by decide)
theorem turn_low : ¬∀ y m, ordinal y (m+1) 1 = ordinal y m (monthDays y m) + 1 :=
  fun h => absurd (h 1 0) (by decide)
theorem annual_low : ¬∀ y, ordinal (y+1) 1 1 = ordinal y 12 (monthDays y 12) + 1 :=
  fun h => absurd (h 0) (by decide)
theorem yearStart_low : ¬∀ y, ∃ n, Transition.Elapsed y 1 1 n :=
  fun h => let ⟨_,p⟩ := h 0; absurd (Transition.elapsedOrdinal p).1 (by decide)

/-! Counts and rows -/
theorem steady_uncut : ¬∀ (t : List _root_.Band) (x : Nat), count t (x+1) = count t x :=
  fun h => absurd (h [⟨1,none⟩] 0) (by decide)
theorem rounded_odd : ¬∀ base d : Nat, adjust (base + (d + 99999)/100000) = base + 2*((d+199999)/200000) :=
  fun h => absurd (h 0 0) (by decide)
theorem paired_odd : ¬∀ base k d : Nat, adjust (base + (d + 99999)/100000) = base + 2*k ↔
    (k = 0 ∧ d = 0) ∨ (2*k*100000 - 200000 < d ∧ d ≤ 2*k*100000) :=
  fun h => absurd (h 0 0 0) (by decide)

/-! Simultaneous tests -/
theorem part_pair_first : ¬∀ (p q : Test Bool Bool) (s : Bool → Bool), localTo q (fun i => !s i) →
    ((∃ z, p z ∧ q z) ↔ (∃ x, p x) ∧ ∃ y, q y) := fun h => by
  obtain ⟨z,a,b⟩ := (h (fun x => x false = true) (fun x => x false = false) (fun i => i)
    (by intro x y e; simp [e false (by decide)])).mpr ⟨⟨fun _ => true,rfl⟩,fun _ => false,rfl⟩
  simp [a] at b
theorem part_pair_second : ¬∀ (p q : Test Bool Bool) (s : Bool → Bool), localTo p s →
    ((∃ z, p z ∧ q z) ↔ (∃ x, p x) ∧ ∃ y, q y) := fun h => by
  obtain ⟨z,a,b⟩ := (h (fun x => x false = true) (fun x => x false = false) (fun i => !i)
    (by intro x y e; simp [e false (by decide)])).mpr ⟨⟨fun _ => true,rfl⟩,fun _ => false,rfl⟩
  simp [a] at b
theorem component_core_separate : ¬∀ (p : Bool → Test Unit Bool), (¬∃ x, ∀ g, p g x) ↔ ∃ g, ¬∃ x, p g x := fun h => by
  obtain ⟨g,n⟩ := (h (fun g x => x () = g)).mp (by rintro ⟨x,k⟩; have a := k true; have b := k false; simp [a] at b)
  exact n ⟨fun _ => g,rfl⟩
theorem least_closed_mono : ¬∀ f : (Unit → Prop) → Unit → Prop, ∀ i, f (lower f) i ↔ lower f i := fun h => by
  have e := h (fun x i => ¬x i) ()
  have t : lower (fun x i => ¬x i) () := fun y k => Classical.byContradiction fun n => n (k () n)
  exact e.mpr t t
theorem robust_nonempty : ¬∀ ok bad : Unit → Prop, (∀ a, ok a → bad a) → lead ok bad :=
  fun h => let ⟨_,k,_⟩ := h (fun _ => False) (fun _ => False) (fun _ => id); k
theorem finite_readings_coverage : ¬∀ (rs : List Bool) (ok bad : Bool → Prop) (vote : Bool → Bool),
    (∀ a ∈ rs, vote a = true ↔ bad a) → ((rs ≠ [] ∧ rs.all vote = true) ↔ robust ok bad) := fun h => by
  have := (h [true] (fun _ => True) (· = true) id (by simp)).mp (by decide)
  exact absurd (this.2 false trivial) (by decide)
theorem finite_readings_votes : ¬∀ (rs : List Bool) (ok bad : Bool → Prop) (vote : Bool → Bool),
    (∀ a, a ∈ rs ↔ ok a) → ((rs ≠ [] ∧ rs.all vote = true) ↔ robust ok bad) := fun h =>
  ((h [true,false] (fun _ => True) (fun _ => False) (fun _ => true) (by decide)).mp (by decide)).2 true trivial
theorem tie_criterion_top : ¬∀ (xs : List (Int × Bool)) (a : Int × Bool),
    (∃ u v, top xs u ∧ top xs v ∧ u.2 ≠ v.2) ↔ ∃ b ∈ xs, b.1 = a.1 ∧ b.2 ≠ a.2 := fun h => by
  obtain ⟨u,v,hu,hv,d⟩ := (h [(1,true),(0,true),(0,false)] (0,true)).mpr ⟨(0,false),by decide,by decide,by decide⟩
  simp only [top,List.mem_cons,List.not_mem_nil,or_false,forall_eq_or_imp,forall_eq] at hu hv
  obtain ⟨rfl|rfl|rfl,a1,a2,a3⟩ := hu <;> obtain ⟨rfl|rfl|rfl,b1,b2,b3⟩ := hv <;> simp_all
theorem eliminate_all_cover : ¬∀ (is : List Int) (es : List Edge), solveTimes is es = true ↔ possible es :=
  fun h => time_no [(0,0,-1)] 0 [0] (by decide) ((h [] _).mp rfl)

/-! Order and dependency -/
theorem bounds_order : ¬∀ (x y : Nat) (P : Nat → Prop), Bounds.Up (· ≤ ·) P →
    ((∀ z, Bounds.Between (· ≤ ·) x y z → P z) ↔ P x) := fun h =>
  absurd ((h 1 0 (fun _ => False) (fun _ _ _ => id)).mp (by unfold Bounds.Between; intro z k; dsimp only at k; omega)) id
theorem bounds_up : ¬∀ (x y : Nat) (P : Nat → Prop), x ≤ y →
    ((∀ z, Bounds.Between (· ≤ ·) x y z → P z) ↔ P x) := fun h =>
  absurd ((h 0 1 (· = 0) (by decide)).mpr rfl 1 (by unfold Bounds.Between; decide)) (by decide)
theorem shorten_ext : ¬∀ (b c : Dependency.Book Unit) (i : Unit) (d : Bool), Dependency.Ends c i d → ∃ t, Dependency.Ends b i t :=
  fun h => by
    obtain ⟨t,p⟩ := h (fun _ => .inr ((),false)) (fun _ => .inl true) () true (.base rfl)
    exact Dependency.flip (b := fun _ => .inr ((),false)) (f := fun _ => True) ⟨⟨(),trivial⟩,by simp,by simp⟩
      (Dependency.determines fun _ => ⟨t,p⟩)
theorem absent_monotone : ¬∀ (f : Nat → Nat) (lo hi t q : Nat), Schedule.gap f lo hi t q →
    ∀ z, lo ≤ z → z ≤ hi → f z ≠ t := fun h =>
  let ⟨f,g,e⟩ := Schedule.nonMonotone; h f 0 2 3 1 g 2 (by decide) (by decide) e
theorem exactGap_nonempty : ¬∀ (f : Nat → Nat) (lo hi t : Nat), (∀ i j, lo ≤ i → i ≤ j → j ≤ hi → f i ≤ f j) →
    ((∀ z, lo ≤ z → z ≤ hi → f z ≠ t) ↔ ∃ q, Schedule.gap f lo hi t q) := fun h => by
  obtain ⟨q,g⟩ := (h id 5 0 0 (by omega)).mp (by omega)
  unfold Schedule.gap at g; omega
theorem exact_direct : ¬∀ x : Priority.Val (Fin 3), Priority.Agrees Priority.three x → x = Priority.killed Priority.three :=
  fun h => by
    have s := (Priority.stop Priority.three 2 Priority.restored.2.2).1
    exact absurd (congrFun (h _ s) 2) (by decide)
theorem ranks_top : ¬∀ (g : Priority.Graph (Fin 3)) (score : Fin 3 → Int), (∀ u v, u ∈ g v → score v < score u) → Priority.Direct g :=
  fun h => by
    obtain ⟨u,m,e⟩ := h Priority.three (fun v => 3 - (v.val : Int)) (by decide) 2 (by decide)
    revert u; decide
theorem stop_stable : ¬∀ (g : Priority.Graph Unit) (n : Nat), Priority.Agrees g (Priority.round g (2*n)) := fun h => by
  have := h (fun _ => []) 0 (); simp [Priority.round] at this

/-! Acts and days -/
theorem preserve_day : ¬∀ (ps : List Choice.Timed) (a : Nat) (t y : Int), y ≤ t →
    ps.map (fun p => Choice.seen p (some (a,t))) = ps.map (fun p => Choice.seen p (some (a,y))) :=
  fun h => absurd (h [⟨[0],(1,1)⟩] 0 1 0 (by decide)) (by decide)
theorem preserve_back : ¬∀ (ps : List Choice.Timed) (a : Nat) (t y : Int), (∀ e ∈ Choice.edges ps, e ≤ t → e ≤ y) →
    ps.map (fun p => Choice.seen p (some (a,t))) = ps.map (fun p => Choice.seen p (some (a,y))) :=
  fun h => absurd (h [⟨[0],(1,1)⟩] 0 0 1 (by decide)) (by decide)
theorem slide_start : ¬∀ (lo t : Int) (cuts : List Int), ∃ y ∈ lo :: cuts, lo ≤ y ∧ y ≤ t :=
  fun h => let ⟨_,_,a,b⟩ := h 1 0 []; absurd (Int.le_trans a b) (by decide)
theorem distinction_included : ¬∀ (s d : Choice.Timed) (as : List Nat) (cal : Juris.Band),
    (∀ r, Choice.legalMove as cal r → Choice.enacted s d r = true) ↔
      ∀ a ∈ as, ∀ t, hit cal t → (Choice.permits s a t ↔ Choice.permits d a t) := fun h => by
  have k := (h ⟨[0],(0,0)⟩ ⟨[],(0,0)⟩ [0] (0,0)).mp (by
    rintro (_|⟨a,t⟩) _
    · rfl
    · simp [Choice.enacted,Choice.seen]) 0 (by decide) 0 (by unfold hit; decide)
  exact absurd (k.mp (by unfold Choice.permits hit; decide)).1 (by decide)
end Needed
