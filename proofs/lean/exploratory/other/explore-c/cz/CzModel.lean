-- proof-id: pf-4bf08b8712d4
import WllLemmas.Force
/-!
Czech Republic, Act No. 247/1995 Coll. (elections to Parliament), ss. 48-51
as amended by Act No. 189/2021 Coll.: the exact seat procedure for the
Chamber of Deputies, as a kernel-evaluable function on natural numbers.

s.48  regions get seats by largest remainders on their valid votes, quota
      = total valid votes / 200 rounded to units;
s.49  thresholds 5 / 8 / 11 percent (party / 2-party / 3+-party coalition);
s.50  first scrutiny in each region, quota = votes of passing lists / (M+2)
      rounded; excess seats taken from the smallest remainders
      (tie: fewer votes);
s.51  second scrutiny on the summed remainders, quota = sum / (k+1) rounded,
      leftovers by largest remainder (tie: larger remainder sum, then votes),
      one excess seat taken from the smallest remainder (tie: fewer votes);
      a party's second-scrutiny seats go to its regions with the largest
      first-scrutiny remainders (s.51(5)).
Every rule that could need a lot is checked to be decided without one.
The flag `rd` selects the reading of the remainder a party carries from a
region where s.50(4) took a seat from it: true = votes not used for its
seats (remainder + quota), false = the remainder of the division.
-/

def lsum : List Nat → Nat
  | [] => 0
  | x :: xs => x + lsum xs

/-- "zaokrouhlené na jednotky": a / b rounded to units, halves up. -/
def rdiv (a b : Nat) : Nat := (2 * a + b) / (2 * b)

def countGt (r : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if r < x then 1 else 0) + countGt r xs

/-- lexicographic "strictly smaller" on pairs -/
def lexLt (a b : Nat × Nat) : Bool := a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)
def lexLt3 (a b : Nat × Nat × Nat) : Bool :=
  a.1 < b.1 || (a.1 == b.1 && lexLt a.2 b.2)

def countLexLt (k : Nat × Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | x :: xs => (if lexLt x k then 1 else 0) + countLexLt k xs
def countLex3Gt (k : Nat × Nat × Nat) : List (Nat × Nat × Nat) → Nat
  | [] => 0
  | x :: xs => (if lexLt3 k x then 1 else 0) + countLex3Gt k xs

/-- s.48: seats of each region (largest remainders). -/
def s48 (total : Nat) (vs : List Nat) : List Nat :=
  let q := rdiv (lsum vs) total
  let rems := vs.map (· % q)
  let left := total - lsum (vs.map (· / q))
  vs.map fun v => v / q + (if countGt (v % q) rems < left then 1 else 0)

/-- s.49: does a list with `v` votes and `c` member parties pass? -/
def passes (vtot v c : Nat) : Bool :=
  let t := if c ≤ 1 then 5 else if c = 2 then 8 else 11
  t * vtot ≤ 100 * v

/-- s.50 in one region: (seats, remainders carried, lot-free?) -/
def s50 (rd : Bool) (M : Nat) (vs : List Nat) : List Nat × List Nat × Bool :=
  let q := rdiv (lsum vs) (M + 2)
  let a := vs.map (· / q)
  let over := lsum a - M
  let keys := vs.map (fun v => (v % q, v))
  let elig := ((a.zip keys).filter (fun p => 0 < p.1)).map (·.2)
  let lose := (a.zip keys).map fun p => decide (0 < p.1) && decide (countLexLt p.2 elig < over)
  let seats := List.zipWith (fun x l => if l then x - 1 else x) a lose
  let rems := List.zipWith (fun v l => if l && rd then v % q + q else v % q) vs lose
  (seats, rems, decide (lsum seats = min (lsum a) M) && decide (over ≤ elig.length))

/-- s.51(2)-(4): second-scrutiny seats per party, and lot-free flag. -/
def s51 (k : Nat) (zb nat : List Nat) : List Nat × Bool :=
  if k = 0 then (zb.map fun _ => 0, true) else
  let q := rdiv (lsum zb) (k + 1)
  let s := zb.map (· / q)
  let got := lsum s
  let keys := List.zipWith (fun z n => (z % q, z, n)) zb nat
  if got < k then
    let r := List.zipWith (fun x key => x + (if countLex3Gt key keys < k - got then 1 else 0)) s keys
    (r, decide (lsum r = k))
  else if got = k + 1 then
    let k2 := List.zipWith (fun z n => (z % q, n)) zb nat
    let elig := ((s.zip k2).filter (fun p => 0 < p.1)).map (·.2)
    let r := List.zipWith (fun x key => if 0 < x && decide (countLexLt key elig < 1) then x - 1 else x) s k2
    (r, decide (lsum r = k))
  else (s, decide (got = k))

def transpose4 (rows : List (List Nat)) : List (List Nat) :=
  [rows.map (fun r => r.getD 0 0), rows.map (fun r => r.getD 1 0),
   rows.map (fun r => r.getD 2 0), rows.map (fun r => r.getD 3 0)]

structure Outcome where
  regionSeats : List Nat     -- s.48
  first : List (List Nat)    -- s.50, per region, per party
  totals : List Nat          -- per party
  perRegion : List (List Nat) -- after s.51(5)
  lotFree : Bool

/-- The whole procedure for 14 regions and the 4 lists that pass s.49. -/
def allocate (rd : Bool) (valid : List Nat) (votes : List (List Nat)) (nat : List Nat) : Outcome :=
  let M := s48 200 valid
  let reg := List.zipWith (fun m vs => s50 rd m vs) M votes
  let first := reg.map (·.1)
  let rems := reg.map (·.2.1)
  let s1 := (transpose4 first).map lsum
  let remByParty := transpose4 rems
  let zb := remByParty.map lsum
  let k := 200 - lsum s1
  let (s2, ok2) := s51 k zb nat
  -- s.51(5): party p's s2 seats go to its regions with the largest remainders
  let extra := List.zipWith (fun n rs => rs.map (fun r => if countGt r rs < n then 1 else 0)) s2 remByParty
  let perRegion := (List.range 14).map fun i =>
    (List.range 4).map fun p => (first.getD i []).getD p 0 + (extra.getD p []).getD i 0
  let distinct := List.zipWith (fun n rs => decide (lsum (rs.map (fun r => if countGt r rs < n then 1 else 0)) = n)) s2 remByParty
  { regionSeats := M, first := first, totals := List.zipWith (· + ·) s1 s2, perRegion := perRegion,
    lotFree := decide (lsum M = 200) && reg.all (·.2.2) && ok2 && distinct.all id }

-- official 2021 results, CZSO open data vysledky.xml (volby.gov.cz/appdata/ps2021/odata/vysledky.xml)
-- party order: SPD, SPOLU, PIRATI+STAN, ANO
def valid2021 : List Nat := [627399, 706634, 335839, 289679, 130303, 377126, 221549, 294415, 273992, 277194, 624290, 324828, 313215, 578627]
def votes2021 : List (List Nat) := [[28859, 251090, 142100, 109588],
  [55105, 203091, 137532, 176100],
  [30183, 97698, 45357, 89509],
  [28874, 76994, 40210, 84107],
  [16629, 26355, 18546, 43081],
  [44774, 74565, 52797, 134322],
  [24384, 50464, 47350, 59515],
  [26661, 84166, 44551, 79463],
  [25673, 78163, 38628, 73556],
  [24729, 77631, 37451, 74113],
  [58427, 187497, 88601, 158362],
  [39759, 79715, 40124, 96714],
  [35662, 87019, 42117, 84534],
  [74191, 119457, 64412, 195176]]
def official2021 : List (List Nat) := [[1, 11, 6, 5],
  [2, 10, 6, 8],
  [1, 5, 2, 5],
  [1, 4, 2, 4],
  [1, 1, 1, 2],
  [2, 3, 2, 7],
  [1, 2, 2, 3],
  [1, 4, 2, 4],
  [1, 4, 2, 3],
  [1, 4, 1, 4],
  [2, 9, 4, 8],
  [1, 4, 2, 5],
  [2, 4, 2, 4],
  [3, 6, 3, 10]]
-- national totals of every list with member count (for s.49 thresholds)
def national2021 : List (Nat × Nat) := [(1493905, 3), (1458140, 1), (839776, 2), (513910, 1), (251562, 1), (250397, 1), (193817, 1), (148463, 1), (71587, 1), (53343, 1), (21804, 1), (16823, 1), (14285, 1), (11531, 1), (8635, 1), (8599, 1), (6775, 1), (5167, 1), (3698, 1), (1648, 1), (639, 1), (586, 1)]
-- index in national2021 of the four passing lists, in party order
def passIdx : List Nat := [3, 0, 2, 1]

def bump (i d : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if i = 0 then (x + d) :: xs else x :: bump (i - 1) d xs

/-- perturbation: `d` more valid votes for ANO 2011 (party 4) in Prague (region 1) -/
def validD (d : Nat) : List Nat := bump 0 d valid2021
def votesD (d : Nat) : List (List Nat) :=
  match votes2021 with
  | [] => []
  | r :: rs => bump 3 d r :: rs
def nationalD (d : Nat) : List (Nat × Nat) :=
  national2021.zip (List.range national2021.length) |>.map fun (vc, i) => if i = 1 then (vc.1 + d, vc.2) else vc
def natPass (d : Nat) : List Nat := passIdx.map fun i => ((nationalD d).getD i (0, 0)).1

/-- s.49: exactly the four lists in `passIdx` pass. -/
def thresholdOk (d : Nat) : Bool :=
  let nv := nationalD d
  let vt := lsum (nv.map (·.1))
  (List.range nv.length).all fun i =>
    let vc := nv.getD i (0, 0)
    passes vt vc.1 vc.2 == passIdx.contains i

def run (rd : Bool) (d : Nat) : Outcome := allocate rd (validD d) (votesD d) (natPass d)


/-- one evaluation of the whole procedure: lot-free and ANO keeps at least 72 seats -/
def okOutcome (o : Outcome) : Bool := o.lotFree && decide (72 ≤ o.totals.getD 3 0)
def okAt (rd : Bool) (d : Nat) : Bool := thresholdOk d && okOutcome (run rd d)

/-! The same procedure with every intermediate list worked out once (`okFast_eq`: equal to `okAt`), for the chunk checks. -/
open WllLemmas.Force

noncomputable def s48F {α : Type} (total : Nat) (vs : List Nat) (go : List Nat → α) : α :=
  nat (rdiv (lsum vs) total) fun q => nats (vs.map (· % q)) fun rems =>
    nat (total - lsum (vs.map (· / q))) fun left =>
      nats (vs.map fun v => v / q + (if countGt (v % q) rems < left then 1 else 0)) go
theorem s48F_eq {α : Type} (total : Nat) (vs : List Nat) (go : List Nat → α) : s48F total vs go = go (s48 total vs) := by
  simp only [s48F, nat_eq, nats_eq]; rfl

noncomputable def s50F {α : Type} (rd : Bool) (M : Nat) (vs : List Nat) (go : List Nat × List Nat × Bool → α) : α :=
  nat (rdiv (lsum vs) (M + 2)) fun q => nats (vs.map (· / q)) fun a => nat (lsum a - M) fun over =>
    pairs (vs.map (fun v => (v % q, v))) fun keys =>
    pairs (((a.zip keys).filter (fun p => 0 < p.1)).map (·.2)) fun elig =>
    listWith bool ((a.zip keys).map fun p => decide (0 < p.1) && decide (countLexLt p.2 elig < over)) fun lose =>
    nats (List.zipWith (fun x l => if l then x - 1 else x) a lose) fun seats =>
    nats (List.zipWith (fun v l => if l && rd then v % q + q else v % q) vs lose) fun rems =>
    bool (decide (lsum seats = min (lsum a) M) && decide (over ≤ elig.length)) fun ok => go (seats, rems, ok)
theorem s50F_eq {α : Type} (rd : Bool) (M : Nat) (vs : List Nat) (go : List Nat × List Nat × Bool → α) :
    s50F rd M vs go = go (s50 rd M vs) := by
  simp only [s50F, nat_eq, nats_eq, pairs_eq, bool_eq, listWith_eq _ bool_eq]; rfl

noncomputable def regF {α : Type} (rd : Bool) : List Nat → List (List Nat) → (List (List Nat × List Nat × Bool) → α) → α
  | m :: ms, v :: vs, go => s50F rd m v fun r => regF rd ms vs fun rs => go (r :: rs)
  | _, _, go => go []
theorem regF_eq {α : Type} (rd : Bool) : ∀ (ms : List Nat) (vs : List (List Nat)) (go : List (List Nat × List Nat × Bool) → α),
    regF rd ms vs go = go (List.zipWith (fun m v => s50 rd m v) ms vs)
  | [], _, _ => by simp [regF]
  | _ :: _, [], _ => by simp [regF]
  | m :: ms, v :: vs, go => by simp only [regF, s50F_eq, regF_eq rd ms vs, List.zipWith_cons_cons]

/-- s.49 on given national totals; `thresholdOk` is the case `nationalD d`. -/
def thresholdOn (nv : List (Nat × Nat)) (vt : Nat) : Bool :=
  (List.range nv.length).all fun i =>
    let vc := nv.getD i (0, 0)
    passes vt vc.1 vc.2 == passIdx.contains i

noncomputable def okRun (rd : Bool) (np valid : List Nat) (votes : List (List Nat)) : Bool :=
  s48F 200 valid fun M => regF rd M votes fun reg =>
  nats ((transpose4 (reg.map (·.1))).map lsum) fun s1 => rows (transpose4 (reg.map (·.2.1))) fun rp =>
  nats (rp.map lsum) fun zb => nat (200 - lsum s1) fun k => nats (s51 k zb np).1 fun s2 =>
  (decide (lsum M = 200) && reg.all (·.2.2) && (s51 k zb np).2 &&
    (List.zipWith (fun n rs => decide (lsum (rs.map (fun r => if countGt r rs < n then 1 else 0)) = n)) s2 rp).all id) &&
  decide (72 ≤ (List.zipWith (· + ·) s1 s2).getD 3 0)

theorem okRun_eq (rd : Bool) (np valid : List Nat) (votes : List (List Nat)) :
    okRun rd np valid votes = okOutcome (allocate rd valid votes np) := by
  simp only [okRun, s48F_eq, regF_eq, nat_eq, nats_eq, rows_eq]; rfl

noncomputable def okFast (rd : Bool) (d : Nat) : Bool :=
  pairs (nationalD d) fun nv => nat (lsum (nv.map (·.1))) (thresholdOn nv) &&
    nats (passIdx.map fun i => (nv.getD i (0, 0)).1) fun np => nats (validD d) fun valid => rows (votesD d) (okRun rd np valid)

theorem okFast_eq (rd : Bool) (d : Nat) : okFast rd d = okAt rd d := by
  simp only [okFast, okRun_eq, nat_eq, nats_eq, pairs_eq, rows_eq]; rfl

def allIn (rd : Bool) (lo : Nat) : Nat → Bool
  | 0 => true
  | n + 1 => allIn rd lo n && okAt rd (lo + n)

theorem allIn_add (rd : Bool) (lo a : Nat) : ∀ b, allIn rd lo (a + b) = (allIn rd lo a && allIn rd (lo + a) b)
  | 0 => by simp [allIn]
  | b + 1 => by
    rw [← Nat.add_assoc]
    simp only [allIn]
    rw [allIn_add rd lo a b, Nat.add_assoc, Bool.and_assoc]

theorem allIn_spec (rd : Bool) (lo : Nat) : ∀ n, allIn rd lo n = true → ∀ d, d < n → okAt rd (lo + d) = true
  | 0, _, d, h => absurd h (Nat.not_lt_zero d)
  | n + 1, h, d, hd => by
    simp only [allIn, Bool.and_eq_true] at h
    rcases Nat.lt_succ_iff_lt_or_eq.mp hd with h1 | h1
    · exact allIn_spec rd lo n h.1 d h1
    · subst h1; exact h.2

/-- The chunk check through the fast form. -/
noncomputable def allFast (rd : Bool) (lo : Nat) : Nat → Bool
  | 0 => true
  | n + 1 => allFast rd lo n && nat (lo + n) (okFast rd)

theorem allFast_eq (rd : Bool) (lo : Nat) : ∀ n, allFast rd lo n = allIn rd lo n
  | 0 => rfl
  | n + 1 => by rw [allFast, allIn, allFast_eq rd lo n, nat_eq, okFast_eq]
