-- proof-id: pf-f88ed147b471
/-!
Iceland, Kosningalög nr. 112/2021, art. 9 (seats per constituency), 109
(constituency seats by d'Hondt) and 110 (adjustment seats), as a
kernel-evaluable function. Ratios are compared by cross-multiplication.
Every maximum is checked to be unique, so no lot (art. 109(3), 110(4)) is needed.
-/
def lsum : List Nat → Nat
  | [] => 0
  | x :: xs => x + lsum xs

def ks : List Nat := [6, 9, 9, 12, 9, 9]   -- kjördæmissæti (art. 9(2))
def js : List Nat := [1, 1, 1, 2, 2, 2]    -- jöfnunarsæti (art. 9(2))
def nLists : Nat := 11

/-- index of the first maximal fraction num/den in a list, and the number of maximal entries -/
def argmaxFrac (xs : List (Nat × Nat)) : Nat × Nat :=
  let best := xs.foldl (fun acc q => if acc.1 * q.2 < q.1 * acc.2 then q else acc) (0, 1)
  let idx := (xs.findIdx? fun q => q.1 * best.2 == best.1 * q.2).getD 0
  (idx, (xs.filter fun q => q.1 * best.2 == best.1 * q.2).length)

/-- art. 109: d'Hondt for `n` seats; second component: no tie needed a lot -/
def dh (vs : List Nat) : Nat → List Nat × Bool
  | 0 => (vs.map fun _ => 0, true)
  | n + 1 =>
    let r := dh vs n
    let a := argmaxFrac (List.zipWith (fun v s => (v, s + 1)) vs r.1)
    (r.1.set a.1 (r.1.getD a.1 0 + 1), r.2 && a.2 == 1)

structure St where
  landNext : List Nat                         -- next landstala divisor increment, per list
  alive : List (Nat × Nat × Nat × Nat)        -- hlutfallstölur: (list, constituency, num, den)
  filled : List Nat                           -- adjustment seats given, per constituency
  dead : List Bool                            -- landstölur deleted (110(6)), per list
  adj : List (List Nat)                       -- adjustment seats [constituency][list]
  ok : Bool

def bumpAt (i : Nat) (xs : List Nat) : List Nat := xs.set i (xs.getD i 0 + 1)

/-- one application of art. 110(3)-(6) -/
def step (q : List Nat) (nat cseats : List Nat) (s : St) : St :=
  let cand := q.filter fun p => !(s.dead.getD p true)
  let lands := cand.map fun p => (nat.getD p 0, cseats.getD p 0 + s.landNext.getD p 1)
  let a := argmaxFrac lands
  let p := cand.getD a.1 0
  let mine := s.alive.filter fun e => e.1 == p
  let b := argmaxFrac (mine.map fun e => (e.2.2.1, e.2.2.2))
  let e := mine.getD b.1 (0, 0, 0, 1)
  let c := e.2.1
  let filled := bumpAt c s.filled
  let alive0 := s.alive.erase e
  let alive := if filled.getD c 0 == js.getD c 0 then alive0.filter (fun x => x.2.1 != c) else alive0
  { landNext := bumpAt p s.landNext, alive := alive, filled := filled,
    dead := (List.range nLists).map fun r => !(alive.any fun x => x.1 == r),
    adj := s.adj.set c (bumpAt p (s.adj.getD c [])),
    ok := s.ok && a.2 == 1 && b.2 == 1 && !mine.isEmpty }

def iter (q : List Nat) (nat cseats : List Nat) : Nat → St → St
  | 0, s => s
  | n + 1, s => iter q nat cseats n (step q nat cseats s)

def colSum (rows : List (List Nat)) (i : Nat) : Nat := lsum (rows.map fun r => r.getD i 0)

structure Out where
  seats : List (List Nat)   -- [constituency][list]
  party : List Nat
  lotFree : Bool
  qual : List Nat

def allocate (votes : List (List Nat)) : Out :=
  let cs := List.zipWith (fun vs n => dh vs n) votes ks
  let cseatsC := cs.map (·.1)
  let nat := (List.range nLists).map (colSum votes)
  let tot := lsum nat
  let q := (List.range nLists).filter fun p => 5 * tot ≤ 100 * nat.getD p 0       -- art. 110(1)
  let cseats := (List.range nLists).map (colSum cseatsC)
  let totals := votes.map lsum
  let hl := (List.range 6).flatMap fun c => q.flatMap fun p =>
    let v := (votes.getD c []).getD p 0
    let s := (cseatsC.getD c []).getD p 0
    [(p, c, v, (s + 1) * totals.getD c 1), (p, c, v, (s + 2) * totals.getD c 1)]
  let s0 : St := { landNext := (List.range nLists).map (fun _ => 1), alive := hl, filled := [0,0,0,0,0,0],
                   dead := (List.range nLists).map (fun p => !(q.contains p)),
                   adj := (List.range 6).map (fun _ => (List.range nLists).map fun _ => 0), ok := true }
  let fin := iter q nat cseats (lsum js) s0
  let seats := List.zipWith (List.zipWith (· + ·)) cseatsC fin.adj
  { seats := seats, party := (List.range nLists).map (colSum seats),
    lotFree := cs.all (·.2) && fin.ok, qual := q }

-- Statistics Iceland table KOS02018 (Urslit althingiskosninga eftir kjordaemi 2024), px.hagstofa.is
-- constituencies: NV, NA, SU, SV, RS, RN ; lists: B, C, D, F, J, L, M, P, S, V, Y
def votes2024 : List (List Nat) := [[2406, 2286, 3249, 3023, 620, 143, 2669, 322, 2871, 486, 0],
  [3445, 2296, 3652, 3475, 924, 183, 3818, 438, 5183, 920, 0],
  [3806, 3571, 6233, 6354, 773, 406, 4322, 422, 5519, 421, 0],
  [3792, 12829, 14997, 7014, 1820, 728, 7689, 1778, 12324, 987, 0],
  [1638, 6581, 6553, 5022, 2091, 388, 3917, 1445, 8541, 1080, 0],
  [1492, 6043, 6459, 4400, 2194, 367, 3284, 2006, 9653, 1080, 42]]
def official2024 : List (List Nat) := [[1, 1, 1, 2, 0, 0, 1, 0, 1, 0, 0],
  [2, 1, 2, 1, 0, 0, 2, 0, 2, 0, 0],
  [2, 1, 2, 2, 0, 0, 1, 0, 2, 0, 0],
  [0, 3, 4, 2, 0, 0, 2, 0, 3, 0, 0],
  [0, 2, 3, 2, 0, 0, 1, 0, 3, 0, 0],
  [0, 3, 2, 1, 0, 0, 1, 0, 4, 0, 0]]

/-- add `d` votes for list `p` in constituency `c` (d may be taken away with `sub`) -/
def addV (c p d : Nat) (sub : Bool) (vs : List (List Nat)) : List (List Nat) :=
  vs.set c ((vs.getD c []).set p (if sub then (vs.getD c []).getD p 0 - d else (vs.getD c []).getD p 0 + d))

-- list indices: B 0, C 1, D 2, F 3, J 4, L 5, M 6, P 7, S 8, V 9, Y 10; constituency SV = 3
def runF (d : Nat) : Out := allocate (addV 3 3 d false votes2024)

/-- The official 2024 result is reproduced in every constituency without a lot. -/
theorem official_2024 : (allocate votes2024).seats = official2024 ∧ (allocate votes2024).lotFree = true ∧
    (allocate votes2024).qual = [0, 1, 2, 3, 6, 8] := by decide +kernel

/-- 107 more votes for Flokkur fólksins (F) in Suðvesturkjördæmi: F's seats in that constituency
fall from 2 to 1 (its adjustment seat moves to Reykjavík north); national totals unchanged. -/
theorem more_votes_fewer_seats_here :
    ((allocate votes2024).seats.getD 3 []).getD 3 0 = 2 ∧
    ((runF 107).seats.getD 3 []).getD 3 0 = 1 ∧ ((runF 107).seats.getD 5 []).getD 3 0 = 2 ∧
    (runF 107).party = (allocate votes2024).party ∧ (runF 107).lotFree = true := by decide +kernel

/-- At 106 the landstölur of F (29394/10) and S (44091/15) are equal: a lot decides. -/
theorem lot_at_106 : (runF 106).lotFree = false ∧ 29394 * 15 = 44091 * 10 := by decide +kernel

def okAt (d : Nat) : Bool := (runF d).lotFree && ((runF d).seats.getD 3 []).getD 3 0 == 2

def allBelow : Nat → Bool
  | 0 => true
  | n + 1 => allBelow n && okAt n

/-- For every d ≤ 105 no lot is needed and F keeps both seats in Suðvesturkjördæmi. -/
theorem minimal_line : allBelow 106 = true := by decide +kernel

/-- The same for each number of votes: the seat is lost at 107, a lot decides at 106, and below that nothing moves. -/
theorem below (n : Nat) (h : allBelow n = true) (d : Nat) (hd : d < n) : okAt d = true := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [allBelow, Bool.and_eq_true] at h
    by_cases e : d = n
    · exact e ▸ h.2
    · exact ih h.1 (by omega)
theorem minimal_exact (d : Nat) (hd : d ≤ 105) : okAt d = true := below 106 minimal_line d (by omega)
/-- Controls: 106 and 107 fail the same test. -/
example : okAt 106 = false ∧ okAt 107 = false := by decide +kernel

/-- No-show: if 160 voters of Samfylkingin (S) in Suðvesturkjördæmi stay home, S gains a seat there. -/
theorem no_show_160 :
    ((allocate votes2024).seats.getD 3 []).getD 8 0 = 3 ∧
    ((allocate (addV 3 8 160 true votes2024)).seats.getD 3 []).getD 8 0 = 4 ∧
    (allocate (addV 3 8 160 true votes2024)).lotFree = true := by decide +kernel

#print axioms official_2024
#print axioms more_votes_fewer_seats_here
#print axioms lot_at_106
#print axioms minimal_line
#print axioms no_show_160
