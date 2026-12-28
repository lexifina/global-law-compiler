import Lift
import Closed
import Bridge
import Contrast
import Spread
import Daily
import Weight
import AdjacentC
import PeriodC
import ShiftC
import BackD
import Merge
import Rank
import ConsumerD

/-! glc-prov: method. For results of this package proved in one direction: the exact form where there is one, and otherwise
a small example in which the converse fails, or in which the result fails once a hypothesis is dropped. Nothing here
is about a law. -/

namespace Support
variable {n : Nat}

theorem moves_not {b : Bool} {x y : Mask n} : Moves b x y ↔ Moves (!b) y x :=
  ⟨reverse,fun h => by have := reverse h; rwa [Bool.not_not] at this⟩

/-- Two rules, each of which holds exactly when the other does. -/
def swap : Positive 2 := ⟨fun x i => x (if i = 0 then 1 else 0),fun h _ e => h _ e⟩

/-- `least` and `greatest` have no converse: a set can lie between the two bounds without being closed either way. -/
theorem bounds_no_converse : let x : Mask 2 := fun i => i = 0
    (Moves true swap.lo x ∧ Moves true x swap.hi) ∧ ¬ Moves true (swap.op x) x ∧ ¬ Moves true x (swap.op x) := by
  refine ⟨⟨?_,?_⟩,?_,?_⟩ <;> unfold Moves <;> decide

/-- `map` and `increase` have no converse: a rule that never looks at the set gives no order on sets. -/
theorem order_no_converse : let w : Threshold 1 := ⟨0,fun _ => 0,0⟩
    let x : Mask 1 := fun _ => true; let y : Mask 1 := fun _ => false
    (∀ s, w.tally x s ≤ w.tally y s) ∧ ¬ Moves true x y := by
  refine ⟨fun s => ?_,by unfold Moves; decide⟩
  induction s with
  | nil => exact Nat.le_refl _
  | cons i s ih => simpa [Threshold.tally] using ih
end Support

namespace Calibrate
variable {w : List Int} {cuts : List Cut} {s : Int} {x : List Int}

/-- `Fits.raise` with its converse: multiplying every weight and the scale by one positive number changes nothing. -/
theorem raise_iff {j : Int} (hj : 0 < j) : Fits w cuts (s*j) (x.map (· * j)) ↔ Fits w cuts s x := by
  refine ⟨fun ⟨a,b,c⟩ => ⟨by simpa using a,?_,fun t m k l => ?_⟩,fun h => h.raise hj⟩
  · rw [timesSum,← Int.mul_assoc] at b; exact Int.eq_of_mul_eq_mul_right (by omega) b
  · rw [c t m k l,timesSelected,← Int.mul_assoc]; exact Int.mul_le_mul_right hj

/-- `Fits.raise` needs a positive factor: multiplied by nothing, weights keep no cut that some set misses. -/
theorem raise_needed : Fits [1] [(1,100)] 1 [100] ∧ ¬ Fits [1] [(1,100)] (1*0) ([100].map (· * 0)) := by
  constructor
  · refine ⟨rfl,by decide,fun c h m l => ?_⟩
    simp only [List.mem_singleton] at h; subst h
    match m, l with
    | [b], _ => cases b <;> simp [selected]
  · intro h; have := h.2.2 (1,100) (by simp) [false] rfl; simp [selected] at this

/-- `excludes` has no converse for a given list of rows: weights can be impossible while the list shows nothing. -/
theorem excludes_no_converse : (∀ x, ¬ Fits [] [] 1 x) ∧ checkDual [] [] 1 0 [] = false := by
  refine ⟨fun x ⟨a,b,_⟩ => ?_,by decide⟩
  cases x <;> simp_all
end Calibrate

namespace Council
open Calibrate

/-- `minimum` and `noCoarser` as one exact statement: the numbers of decimals that work are six and more. -/
theorem feasible_iff (d : Nat) : Feasible d ↔ 6 ≤ d := by
  refine ⟨minimum.2 d,fun h => ?_⟩
  obtain ⟨x,p,f⟩ := minimum.1
  have pos : (0:Int) < 10^(d-6) := Int.pow_pos (by decide)
  refine ⟨x.map (· * 10^(d-6)),?_,?_⟩
  · intro v m; obtain ⟨u,k,rfl⟩ := List.mem_map.mp m; exact Int.mul_nonneg (p u k) (Int.le_of_lt pos)
  · have := f.raise pos; rwa [← Int.pow_add,Nat.add_sub_cancel' h] at this

/-- The same for weights of either sign, which is what `noCoarser` excludes. -/
theorem coarse_iff (d : Nat) : (∀ x, ¬ Fits people tests (10^d) x) ↔ d ≤ 5 := by
  refine ⟨fun h => ?_,noCoarser d⟩
  apply Classical.byContradiction; intro k
  obtain ⟨x,_,f⟩ := (feasible_iff d).mpr (by omega); exact h x f
end Council

namespace Boundary

/-- `bound` and `optimum` are reached: for every number of seats above the number of parties left out, the least number
of votes and of ballots given there really occur, so neither can be raised. -/
theorem bound_tight (s n : Nat) (a : 0 < n) (b : n+1 < s) :
    (∃ ws ys, Full s (n+1) (least s n) ws ys 0 ∧ least s n ≤ s * ballots s (least s n)) ∧
    ∀ v c ws ys rest, Full s (n+1) v ws ys rest → v ≤ s*c → least s n ≤ v ∧ ballots s (least s n) ≤ c :=
  ⟨⟨_,_,(attain s n a b).1,(attain s n a b).2.2.2.2.2.2⟩,fun _ _ _ _ _ f m => (optimum f m).2⟩
end Boundary

namespace Packed

/-- `certify` has no converse: a wrong set of planes is refused though the two columns are the same. -/
theorem certify_no_converse : verify ⟨[0],[0],0⟩ ⟨[0],[0],0⟩ ⟨0,0,[0],0,0⟩ = false := by decide
end Packed

namespace Trade
variable {a b c d x y : Cell}

/-- The exact scope of `obstruction`: whole-number weights with one threshold can copy the four decisions unless two
of them pass while the two with the same members in total fail. There are two such patterns; `hit` is one, and
`hit` with the middle groups exchanged is the other. -/
theorem weights_iff :
    (∃ A B C D I q : Int,
      let V := a.power+b.power+c.power+d.power+x.power+y.power
      let S := a.s+b.s+c.s+d.s+x.s+y.s
      (met V S a c x ↔ q ≤ A+C+I) ∧ (met V S b d x ↔ q ≤ B+D+I) ∧
      (met V S a b x ↔ q ≤ A+B+I) ∧ (met V S c d x ↔ q ≤ C+D+I)) ↔
    ¬ hit a b c d x y ∧ ¬ hit a c b d x y := by
  have v : a.power+c.power+b.power+d.power+x.power+y.power = a.power+b.power+c.power+d.power+x.power+y.power := by omega
  have s : a.s+c.s+b.s+d.s+x.s+y.s = a.s+b.s+c.s+d.s+x.s+y.s := by omega
  unfold hit; dsimp only; rw [v,s]
  generalize met _ _ a c x = p; generalize met _ _ b d x = q
  generalize met _ _ a b x = r; generalize met _ _ c d x = t
  constructor
  · rintro ⟨A,B,C,D,I,k,h1,h2,h3,h4⟩
    constructor
    · rintro ⟨e1,e2,e3,e4⟩; rw [h1] at e1; rw [h2] at e2; rw [h3] at e3; rw [h4] at e4; omega
    · rintro ⟨e1,e2,e3,e4⟩; rw [h3] at e1; rw [h4] at e2; rw [h1] at e3; rw [h2] at e4; omega
  · rintro ⟨h1,h2⟩
    have use (u1 u2 u3 u4 : Int) (e : u1+u2 = u3+u4) (k1 : p ↔ 1 ≤ u1) (k2 : q ↔ 1 ≤ u2) (k3 : r ↔ 1 ≤ u3)
        (k4 : t ↔ 1 ≤ u4) : ∃ A B C D I k : Int, (p ↔ k ≤ A+C+I) ∧ (q ↔ k ≤ B+D+I) ∧ (r ↔ k ≤ A+B+I) ∧ (t ↔ k ≤ C+D+I) := by
      refine ⟨0,u3,u1,u4-u1,0,1,?_,?_,?_,?_⟩
      · rw [k1]; omega
      · rw [k2]; omega
      · rw [k3]; omega
      · rw [k4]; omega
    by_cases p <;> by_cases q <;> by_cases r <;> by_cases t <;> simp_all only [not_true_eq_false,not_false_eq_true,
      and_true,and_false,true_iff,false_iff]
    all_goals first
      | exact use 1 1 1 1 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 0 0 0 0 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 1 1 2 0 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 1 1 0 2 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 2 0 1 1 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 0 2 1 1 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 1 0 1 0 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 1 0 0 1 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 0 1 1 0 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 0 1 0 1 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 1 (-1) 0 0 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use (-1) 1 0 0 (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 0 0 1 (-1) (by decide) (by decide) (by decide) (by decide) (by decide)
      | exact use 0 0 (-1) 1 (by decide) (by decide) (by decide) (by decide) (by decide)
end Trade

namespace Roster
open Trade

/-- `floor` cannot be improved in any of its three numbers: eight members with 564 shares and a table with 15 shares
both occur. -/
theorem floor_tight : (test xs26 = true ∧ xs26.length = 8 ∧ total xs26 = 564) ∧ test xs15 = true ∧ total xs15 = 15 :=
  ⟨⟨(complete _ _ _ _ _ _).mpr (by decide),by decide,by decide⟩,(complete _ _ _ _ _ _).mpr (by decide),by decide⟩

/-- The same table with the two passing and the two failing sets exchanged in every row. -/
def turn (x : Row) : Row := ⟨x.shares,x.r,x.t,x.p,x.q⟩

theorem keep_all (xs : Table) : xs.filter (fun _ => true) = xs := List.filter_eq_self.mpr (by simp)

theorem turn_filter (f : Pick) (xs : Table) :
    voice ((xs.map turn).filter f) = voice (xs.filter fun x => f (turn x)) ∧
    total ((xs.map turn).filter f) = total (xs.filter fun x => f (turn x)) := by
  induction xs with
  | nil => exact ⟨rfl,rfl⟩
  | cons x xs ih =>
    simp only [List.map_cons,List.filter_cons]
    split <;> simp_all [voice,total,turn]

theorem turn_accept (f : Pick) (xs : Table) : accept (xs.map turn) f = accept xs fun x => f (turn x) := by
  have e := turn_filter f xs; have w := turn_filter (fun _ => true) xs
  simp only [keep_all] at w
  simp only [accept,e.1,e.2,w.1,w.2]

theorem turn_score (ws : List Int) (f : Pick) (xs : Table) : score ws f (xs.map turn) = score ws (fun x => f (turn x)) xs := by
  induction ws generalizing xs with
  | nil => rfl
  | cons w ws ih => cases xs with
    | nil => rfl
    | cons x xs => simp [score,ih]

/-- `impossible` and `useTest` have no converse: a table can satisfy the whole result and fail the test, because the test
also fixes which two sets are the ones that pass. -/
theorem impossible_no_converse : test (xs26.map turn) = false ∧ Result (xs26.map turn) := by
  have ok := floor_tight.1.1
  refine ⟨?_,?_,fun ws k h => ?_⟩
  · have : accept xs26 Row.r = false := by
      simp only [test,Bool.and_eq_true,Bool.not_eq_true'] at ok; exact ok.1.2
    have e : accept (xs26.map turn) Row.p = false := by rw [turn_accept]; exact this
    simp [test,e]
  · have := floor ok
    have w := (turn_filter (fun _ => true) xs26).2; simp only [keep_all] at w
    rwa [List.length_map,w]
  · refine impossible ok ws k fun f => ?_
    have := h fun x => f (turn x)
    rw [turn_accept,turn_score] at this; exact this
end Roster

namespace Notice

/-- `samePick` as an exact statement. -/
theorem pick_iff {w : Nat} {A B : Cal} {p : Pick} (h : Ready w A B p) (q : Pick) : Ready w A B q ↔ q = p :=
  ⟨fun k => samePick k h,fun e => e ▸ h⟩

theorem legal_later {n T U : Nat} (k : T ≤ U) {A : Cal} (h : Legal n T A) : Legal n U A :=
  ⟨h.1,fun t m => Nat.le_trans (h.2.1 t m) k,
    (flat k fun t a _ m => Nat.not_le_of_lt a (h.2.1 t m)).trans h.2.2⟩

/-- `minimum` as an exact statement: when notice is one day short, two calendars that defeat every rule end on any
given day exactly from the stated day on. -/
theorem challenge_iff {n w : Nat} (a : 2 ≤ n) (b : 2 ≤ w) (T : Nat) :
    (∃ d A B X Y, Challenge n w (w-2) d T A B X Y) ↔ late n w ≤ T := by
  constructor
  · rintro ⟨d,A,B,X,Y,c⟩; exact (minimum c (by omega)).1
  · intro k
    have c := fork (h:=w-2) a b (by omega)
    exact ⟨_,_,_,_,_,legal_later k c.a,legal_later k c.b,legal_later k c.x,legal_later k c.y,c.l,c.r,c.p,c.q,c.s⟩

/-- `cannotBeat` as an exact statement about the last day. -/
theorem days_iff (T : Nat) : (∃ d A B X Y, Challenge 15 10 8 d T A B X Y) ↔ 47 ≤ T :=
  challenge_iff (n:=15) (w:=10) (by decide) (by decide) T

/-- `streaming` and `guaranteed` need the notice period: with none, a partner two days ahead is not yet visible. -/
theorem notice_needed : report 2 0 1 [1] [2] ≠ logAt 1 (merge 2 [1] [2]) := by
  simp [report,takeTo,merge,logAt,mark]

/-- They need the lists in order: out of order, the merge drops the later partner and misses the pair. -/
theorem order_needed : Can 1 (days [5,1]) (days [1]) ∧ merge 1 [5,1] [1] = none :=
  ⟨⟨1,1,by simp [Good,days]⟩,by simp [merge]⟩
end Notice

namespace RuleSpan.Compare

/-- `implyCut` and `challenger` together: one cut is at least as strict as another exactly when every result that
passes the first passes the second. -/
theorem implied_iff {f g : Fraction} (hf : SoundCut f) (hg : SoundCut g) :
    tighter g f = false ↔ ∀ v b, 0 < b → f.applies v b = true → g.applies v b = true := by
  refine ⟨implyCut hf hg,fun h => ?_⟩
  rw [Bool.eq_false_iff]; intro t
  obtain ⟨w,_,k,p,q,_⟩ := challenger hf hg t
  rw [h _ _ k.1 p] at q; contradiction

/-- `priceOrder` with its converse. -/
theorem price_iff {f g : Fraction} (hf : SoundCut f) (hg : SoundCut g) :
    tighter g f = false ↔ ∀ b, 0 < b → weight g b b ≤ weight f b b := by
  rw [implied_iff hf hg]
  constructor
  · intro h b p; exact (price hg b _).mp (h _ b p ((price hf b _).mpr (Nat.le_refl _)))
  · intro h v b p k; exact (price hg b v).mpr (Nat.le_trans (h b p) ((price hf b v).mp k))

/-- `trimTest` needs a real poll: with more votes than voters a cut above the whole is not the same as none. -/
theorem trim_needed : (trim ⟨3,2,.strict⟩).applies 5 4 ≠ (⟨3,2,.strict⟩ : Fraction).applies 5 4 := by decide

/-- `price` and `shift` need a cut of at most the whole. -/
theorem sound_needed : ¬ ((⟨3,1,.inclusive⟩ : Fraction).applies 2 1 = true ↔ weight ⟨3,1,.inclusive⟩ 1 1 ≤ 2) ∧
    weight ⟨2,1,.inclusive⟩ (1+1*1) (1+1*1) ≠ weight ⟨2,1,.inclusive⟩ 1 1 + 2*1 := by decide

/-- `reducePeriod` without the upper limit on the cut: a denominator above zero is enough. -/
theorem period_iff (f : Fraction) (h : 0 < f.denominator) (b : Nat) :
    f.denominator ∣ b * f.numerator ↔ period f ∣ b := by
  unfold period
  have g : 0 < Nat.gcd f.denominator f.numerator := Nat.gcd_pos_of_pos_left _ h
  obtain ⟨u,hu⟩ := Nat.gcd_dvd_left f.denominator f.numerator
  obtain ⟨v,hv⟩ := Nat.gcd_dvd_right f.denominator f.numerator
  have co : Nat.Coprime u v := by
    have := Nat.coprime_div_gcd_div_gcd g
    rwa [Nat.div_eq_of_eq_mul_right g hu,Nat.div_eq_of_eq_mul_right g hv] at this
  rw [Nat.div_eq_of_eq_mul_right g hu]
  constructor
  · intro d
    have e : Nat.gcd f.denominator f.numerator * u ∣ Nat.gcd f.denominator f.numerator * (b*v) := by
      rw [← hu,Nat.mul_left_comm,← hv]; exact d
    exact co.dvd_of_dvd_mul_right (Nat.dvd_of_mul_dvd_mul_left g e)
  · rintro ⟨k,rfl⟩
    refine ⟨k*v,?_⟩
    calc u*k*f.numerator = u*k*(Nat.gcd f.denominator f.numerator * v) := by rw [← hv]
      _ = Nat.gcd f.denominator f.numerator * u * (k*v) := by ac_rfl
      _ = f.denominator*(k*v) := by rw [← hu]

theorem period_needed : ¬ (0 ∣ 1 * 0 ↔ period ⟨0,0,.inclusive⟩ ∣ 1) := by decide
end RuleSpan.Compare

namespace RuleSpan.Lex

/-- `disjoint` and `marksND` have no converse: a listed term printed without its mark leaves clean text and no repeated
fact, and is not aligned. -/
theorem aligned_no_converse : let D : Book := [⟨['x'],⟨0,1,.inclusive⟩⟩]; let ps : List Piece := [⟨"x",none⟩]
    clean D (printText ps).toList = true ∧ (emitFacts 0 ps).Nodup ∧ ¬ aligned D ps := by
  refine ⟨by decide,by decide,fun h => ?_⟩
  have := (h ⟨0,⟨['x'],⟨0,1,.inclusive⟩⟩⟩).mpr ⟨by simp,by simp,[],[],rfl,by decide⟩
  simp [emitFacts] at this

/-- `late` and `nested` have no converse: a prefix order of lengths says nothing of the letters. -/
theorem prefix_no_converse : ['a'].length ≤ ['b'].length ∧ ¬ ['a'] <+: ['b'] := by decide
open List in
theorem dups_sub {α} [BEq α] [LawfulBEq α] : ∀ (n : Nat) (l : List α), l.length ≤ n → l.eraseDups <+ l
  | _, [], _ => by simp
  | n+1, a::l, h => by
    rw [eraseDups_cons]
    exact ((dups_sub n _ (Nat.le_trans (length_filter_le _ _) (Nat.le_of_succ_le_succ h))).trans filter_sublist).cons_cons a

open List in
theorem found_order (D : Book) (s : Text) : (findAll D s).Pairwise (fun h k => h.atCp ≤ k.atCp) := by
  refine Pairwise.sublist (dups_sub _ _ (Nat.le_refl _)) ?_
  have at_ {i h} (m : h ∈ probe D s i) : h.atCp = i := by
    obtain ⟨_,_,rfl⟩ := mem_map.mp m; rfl
  unfold area; rw [pairwise_flatMap]
  refine ⟨fun i _ => ?_,?_⟩
  · exact pairwise_of_forall_mem_list fun h m k n => by rw [at_ m,at_ n]; exact Nat.le_refl _
  · exact (pairwise_lt_range' (s := 0) (n := s.length)).imp fun l h m k n => by
      rw [at_ m,at_ n]; exact Nat.le_of_lt l

open List in
/-- `guardOriginal` with its converse, for any book: the search returns the printed facts, in their order, exactly when
the two have the same members. -/
theorem original_iff (D : Book) (ps : List Piece) :
    findAll D (printText ps).toList = emitFacts 0 ps ↔ aligned D ps := by
  refine ⟨fun e => ?_,fun ok => ?_⟩
  · unfold aligned; rw [← e]; exact (lex01 D _).1
  · have m := (perm_ext_iff_of_nodup (lex01 D (printText ps).toList).2 (marksND ok)).mpr
      (fun h => ((lex01 D _).1 h).trans (ok h).symm)
    have e : (emitFacts 0 ps).Pairwise (fun h k => h.atCp < k.atCp) :=
      (emission 0 ps).2.imp_of_mem fun p _ l => by
        have := (Fact.bound ((ok _).mp p)).1; omega
    refine Perm.eq_of_pairwise (le := fun h k => h.atCp ≤ k.atCp) ?_ (found_order D _) (e.imp Nat.le_of_lt) m
    intro h k p q a b
    have p := m.mem_iff.mp p
    have tri := pairwise_iff_getElem.mp e
    obtain ⟨i,hi,rfl⟩ := getElem_of_mem p; obtain ⟨j,hj,rfl⟩ := getElem_of_mem q
    rcases Nat.lt_trichotomy i j with l|l|l
    · have := tri i j hi hj l; omega
    · subst l; rfl
    · have := tri j i hj hi l; omega
end RuleSpan.Lex

/-! The hypotheses of the results below are met. -/

namespace Support
/-- `greatest`, `certified` and `increase` on the pair of rules above and on one weighted rule. -/
theorem premises : (Moves true swap.hi (swap.op swap.hi) ∧ Moves true (swap.op swap.lo) swap.lo) ∧
    swap.ranked true swap.lo (fun _ => 0) ∧
    (Moves true (fun _ : Fin 1 => false) (fun _ => true) ∧
      (⟨0,fun _ => 2,1⟩ : Threshold 1).tally (fun _ => false) [0] < (⟨0,fun _ => 2,1⟩ : Threshold 1).tally (fun _ => true) [0]) := by
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩,?_,?_⟩ <;> (try unfold Moves) <;> decide
end Support

namespace Trade
/-- `obstruction` in whole numbers for the table with eight members. -/
theorem hit_at : hit {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=127} {n:=1,s:=127} {n:=2,s:=306} {n:=0,s:=0} ∧ SumTest Int :=
  ⟨by decide,integers⟩
end Trade

namespace Notice
/-- `cannotBeat`, `rulesOut`, `block` and `samePick`: the four calendars of `shortest` meet every hypothesis. -/
theorem premises : ∃ d A B X Y, Challenge 15 10 8 d 47 A B X Y ∧ Seen d 8 A X ∧ Seen d 8 B Y ∧ Can 10 A B ∧ Can 10 X Y ∧
    Split 10 d A B X Y := by
  obtain ⟨d,A,B,X,Y,c,_⟩ := shortest; exact ⟨d,A,B,X,Y,c,c.l,c.r,c.p,c.q,c.s⟩

theorem ready_at : Ready 1 (days [1]) (days [1]) (some (1,1)) := by
  have := readyMerge (xs := [1]) (ys := [1]) 1 (by simp [OrdList]) (by simp [OrdList])
  simpa [merge] using this
end Notice

namespace RuleSpan
/-- `priceOrder` and `shift` on a simple and a two-thirds majority. -/
theorem Compare.premises : SoundCut ⟨2,3,.inclusive⟩ ∧ SoundCut ⟨1,2,.strict⟩ ∧
    tighter ⟨1,2,.strict⟩ ⟨2,3,.inclusive⟩ = false := by unfold SoundCut; decide

/-- `complete` and `invariant`: the shelf is safe and an edit of a text is inspected. -/
theorem Session.premises : Lex.safe Contrast.small = true ∧ (inspect Contrast.small [] Contrast.add).isSome = true :=
  ⟨Contrast.good,by rw [Contrast.live]; rfl⟩
end RuleSpan

/-- `guardOriginal`: one marked term of the shelf passes the check. -/
theorem original_at : alignedList [⟨"過半数",some ⟨1,2,.strict⟩⟩] = true := by decide
