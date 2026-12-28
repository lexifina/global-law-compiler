-- proof-id: pf-62ed570f9480
-- Adapted from wlform-lean evidence/Bands, Week, Resolve (Init only).
-- Count rows, not distinct labels. Half-open; none means no ceiling.
structure Band where
  lo : Nat
  stop : Option Nat

def covers (b : Band) (x : Nat) : Bool :=
  decide (b.lo ≤ x) && match b.stop with
  | none => true
  | some y => decide (x < y)

def count (t : List Band) (x : Nat) := (t.filter (fun b => covers b x)).length

def cuts : List Band → List Nat
  | [] => []
  | b :: t => b.lo :: (b.stop.toList ++ cuts t)

def check (t : List Band) : Bool :=
  (0 :: cuts t).all fun x => count t x == 1

theorem steady (t : List Band) (x : Nat) (h : x+1 ∉ cuts t) :
    count t (x+1) = count t x := by
  induction t with
  | nil => rfl
  | cons b t ih =>
    simp only [cuts, List.mem_cons, List.mem_append, not_or] at h
    have eq : covers b (x+1) = covers b x := by
      obtain ⟨l,s⟩ := b
      have left : (l ≤ x+1) ↔ (l ≤ x) := by simp at h; omega
      cases s <;> simp [covers, left] at h ⊢
      congr 1
      simp only [decide_eq_decide]
      omega
    specialize ih h.2.2
    unfold count at *
    simp only [List.filter_cons, eq]
    split <;> simp [ih]

theorem exactCover (t : List Band) : check t = true ↔ ∀ x, count t x = 1 := by
  simp only [check, List.all_eq_true, beq_iff_eq]
  constructor
  · intro h x
    induction x with
    | zero => exact h 0 (by simp)
    | succ x ih =>
      by_cases m : x+1 ∈ cuts t
      · exact h (x+1) (by simp [m])
      · exact (steady t x m).trans ih
  · exact fun h x _ => h x

-- One check in terms of elapsed days from New Year. Month 13 denotes next New Year.
def offset (m : Nat) : Nat :=
 match m with
 | 1 => 0 | 2 => 31 | 3 => 59 | 4 => 90 | 5 => 120 | 6 => 151
 | 7 => 181 | 8 => 212 | 9 => 243 | 10 => 273 | 11 => 304 | 12 => 334 | _ => 365

def start (y m : Nat) := offset m +
 if m ≥ 3 ∧ (y % 400 = 0 ∨ y % 4 = 0 ∧ y % 100 ≠ 0) then 1 else 0

def valid (y m d : Nat) : Bool :=
 decide (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ start y m < start y m + d ∧ start y m + d ≤ start y (m+1))

-- Independent rule: day fits in named month's length; leap years via divisibility.
def lengthOf (y m : Nat) :=
 if m = 2 then if 4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y) then 29 else 28
 else if m = 4 ∨ m = 6 ∨ m = 9 ∨ m = 11 then 30 else 31

theorem boundaries (y m : Nat) (h : 1 ≤ m) (k : m ≤ 12) :
    start y (m+1) = start y m + lengthOf y m := by
 have l : (y % 400 = 0 ∨ y % 4 = 0 ∧ y % 100 ≠ 0) ↔
    (4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y)) := by
    simp only [Nat.dvd_iff_mod_eq_zero]; omega
 have months : m=1 ∨ m=2 ∨ m=3 ∨ m=4 ∨ m=5 ∨ m=6 ∨ m=7 ∨ m=8 ∨ m=9 ∨ m=10 ∨ m=11 ∨ m=12 := by omega
 rcases months with h|h|h|h|h|h|h|h|h|h|h|h <;> subst m <;>
   by_cases b : (4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y)) <;>
   simp [start,offset,lengthOf,l,b]

theorem calendar (y m d : Nat) : valid y m d = true ↔
    0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m := by
 simp only [valid, decide_eq_true_eq]
 by_cases h : 1 ≤ m ∧ m ≤ 12
 · rw [boundaries y m h.1 h.2]; omega
 · omega
#print axioms calendar
-- Days to New Year's Day after n completed years; Monday = day zero.
def elapsed (n : Nat) := 365*n + n/4 + n/400 - n/100

def byYears : Nat → Nat
 | 0 => 0
 | n+1 => byYears n + (if 4 ∣ n+1 ∧ (¬100 ∣ n+1 ∨ 400 ∣ n+1) then 366 else 365)

theorem countYears (n : Nat) : elapsed n = byYears n := by
 induction n with
 | zero => rfl
 | succ n ih =>
   rw [byYears, ← ih]
   have t4 : (n+1)/4 = n/4 + (if 4 ∣ n+1 then 1 else 0) := by split <;> omega
   have t100 : (n+1)/100 = n/100 + (if 100 ∣ n+1 then 1 else 0) := by split <;> omega
   have t400 : (n+1)/400 = n/400 + (if 400 ∣ n+1 then 1 else 0) := by split <;> omega
   have bound : n/100 ≤ 365*n := by omega
   have cent : 100 ∣ n+1 → 4 ∣ n+1 := fun h => Nat.dvd_trans (by decide : 4 ∣ 100) h
   have quad : 400 ∣ n+1 → 100 ∣ n+1 := fun h => Nat.dvd_trans (by decide : 100 ∣ 400) h
   unfold elapsed
   rw [t4,t100,t400]
   have h0 : n/100 ≤ 365*n + n/4 + n/400 := Nat.le_trans bound (Nat.le_trans (Nat.le_add_right ..) (Nat.le_add_right ..))
   rw [← Nat.sub_add_comm h0]
   by_cases a : 4 ∣ n+1 <;> by_cases b : 100 ∣ n+1 <;> by_cases c : 400 ∣ n+1 <;> simp [a,b,c] <;> omega

def matchesDay (y m d w : Nat) : Bool := valid y m d &&
 decide ((elapsed (y-1) + start y m + d - 1) % 7 = w)

theorem weekday (y m d w : Nat) : matchesDay y m d w = true ↔
  (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m) ∧
  (byYears (y-1) + start y m + d - 1) % 7 = w := by
 rw [matchesDay, Bool.and_eq_true, calendar, decide_eq_true_eq, countYears]
-- IDs include scope. The grouping can be arbitrary. 'present' means operative body supplied.
inductive Tree where
 | leaf (id : Nat) (present : Bool)
 | fork (a b : Tree)

def Tree.live : Tree → List Nat
 | .leaf n b => if b then [n] else []
 | .fork a b => a.live ++ b.live

inductive Has (n : Nat) : Tree → Prop where
 | here : Has n (.leaf n true)
 | left {a b} : Has n a → Has n (.fork a b)
 | right {a b} : Has n b → Has n (.fork a b)

theorem indexOk (t : Tree) (n : Nat) : n ∈ t.live ↔ Has n t := by
 induction t with
 | leaf m b =>
   cases b
   · constructor
     · simp [Tree.live]
     · intro h; cases h
   · simp only [Tree.live,↓reduceIte,List.mem_singleton]
     constructor
     · rintro rfl; exact .here
     · intro h; cases h; rfl
 | fork a b ih jh =>
   rw [Tree.live, List.mem_append, ih, jh]; constructor
   · rintro (h|h); exact .left h; exact .right h
   · intro h; cases h with
     | left h => exact Or.inl h
     | right h => exact Or.inr h

def resolves (t : Tree) (targets : List Nat) : Bool :=
 targets.all (fun n => t.live.contains n)
theorem resolveAll (t : Tree) (xs : List Nat) : resolves t xs = true ↔ ∀ n ∈ xs, Has n t := by
 simp [resolves, List.all_eq_true, indexOk]
#print axioms resolveAll
#print axioms weekday
#print axioms exactCover
-- Consecutive labels within one complete sibling series, including reserved slots.
def numbered : Nat → List Nat → Bool
 | _, [] => true
 | n, a :: t => (a == n) && numbered (n+1) t

theorem consecutive (n : Nat) (xs : List Nat) : numbered n xs = true ↔
    ∀ i a, xs[i]? = some a → a = n+i := by
 induction xs generalizing n with
 | nil => simp [numbered]
 | cons x xs ih =>
   simp only [numbered, Bool.and_eq_true, beq_iff_eq, ih]
   constructor
   · rintro ⟨e,h⟩ i a hi
     cases i with
     | zero => simp at hi; omega
     | succ j => simp at hi; specialize h j a hi; omega
   · intro h
     constructor
     · exact h 0 x rfl
     · intro i a g; specialize h (i+1) a g; omega
#print axioms consecutive

-- One circuit with unary Boolean steps composes to a unary return map.
def fixedCount (f : Bool → Bool) : Nat :=
 (if f false then 0 else 1) + (if f true then 1 else 0)
theorem oneFixed (f : Bool → Bool) : fixedCount f = 1 ↔
    ∃ x, f x = x ∧ ∀ y, f y = y → y = x := by
 simp only [Bool.exists_bool, Bool.forall_bool, fixedCount]
 cases h : f false <;> cases j : f true <;> simp

theorem outside (f : Bool → Bool) : fixedCount f = 1 ↔ f false = f true := by
 unfold fixedCount; cases f false <;> cases f true <;> decide
#print axioms oneFixed
#print axioms outside

-- Strict majority of a specified denominator, contrasted with half or more.
def majority (votes total : Nat) (strict : Bool) :=
 if strict then decide (votes ≥ total/2 + 1) else decide (votes ≥ (total+1)/2)
theorem overOthers (v t : Nat) (s : Bool) (h : v ≤ t) :
 majority v t s = true ↔ (if s then v > t-v else v ≥ t-v) := by
 cases s <;> simp [majority] <;> omega
#print axioms overOthers

/-! Controls: rows that overlap or leave a gap are refused, the century rule is applied, and half is no strict majority. -/
example : check [⟨0,some 2⟩,⟨2,none⟩] = true ∧ check [⟨0,some 2⟩,⟨1,none⟩] = false ∧ check [⟨0,some 2⟩,⟨3,none⟩] = false := by decide
example : valid 1900 2 29 = false ∧ valid 2000 2 29 = true := by decide
example : majority 5 10 true = false ∧ majority 5 10 false = true := by decide
