-- proof-id: pf-e8390ee9b141
/-
  South Korea, Public Official Election Act (공직선거법) art. 189(1)-(3), 22nd National Assembly election (10 Apr 2024).
  Official PR list votes: NEC, "제22대 국회의원선거 정당별 득표수 현황" (nec.go.kr, bcIdx=265654, xlsx sha256
  ec8ae4c29fafa9353333c494758c103040f6ffd952b8a166b54e89f73fe0a190).
  Seat-allocating parties (art. 189(1)): DU 더불어민주연합, FU 국민의미래, JK 조국혁신당, GH 개혁신당 (>= 3 %),
  DP 더불어민주당 (161 districts), PPP 국민의힘 (90 districts); DP and PPP ran no PR list (0 votes).
  I = district winners not nominated by a seat-allocating party (새로운미래 1, 진보당 1) = 2.
  Order of parties in every vector: [DU, FU, JK, GH, DP, PPP].
-/
def votes : List Nat := [7567459, 10395264, 6874278, 1025775, 0, 0]
def T : Nat := votes.foldl (· + ·) 0
def PRseats : Nat := 46

/-- art. 189(2)1: ((300 - I) * share - d) / 2, rounded at the first decimal (half up); below 1 counts as 0.
    With share = v / T: floor(((300-I) v - d T + T) / (2 T)), and 0 when that is below 1. -/
def linked (I v d : Nat) : Nat :=
  let A := (300 - I) * v + T
  let B := d * T
  if A < B + 2 * T then 0 else (A - B) / (2 * T)

def linkedAll (I : Nat) (ds : List Nat) : List Nat :=
  (votes.zip ds).map (fun (v, d) => linked I v d)

/-- art. 189(2)3 with 2 (second sentence): 46 * l_i / sum l, integer parts first, then largest decimals. -/
def adjust (ls : List Nat) : List Nat :=
  let S := ls.foldl (· + ·) 0
  let fl := ls.map (fun l => PRseats * l / S)
  let rm := ls.map (fun l => PRseats * l % S)
  let left := PRseats - fl.foldl (· + ·) 0
  (fl.zip rm).map (fun (f, r) => if (rm.filter (fun r' => r' > r)).length < left then f + 1 else f)

/-- no lot under art. 189(2)2: the decimal of the last party served differs from the first one not served -/
def noTie (ls : List Nat) : Bool :=
  let S := ls.foldl (· + ·) 0
  let rm := (ls.map (fun l => PRseats * l % S))
  let fl := ls.map (fun l => PRseats * l / S)
  let left := PRseats - fl.foldl (· + ·) 0
  rm.all (fun r => r == 0 || (rm.filter (fun r' => r' == r)).length == 1) && left < rm.length

def districts2024 : List Nat := [0, 0, 0, 1, 161, 90]

-- the official 2024 outcome is reproduced: linked seats 44/60/40/5 (sum 149 > 46), PR seats 14/18/12/2
theorem actual_linked : linkedAll 2 districts2024 = [44, 60, 40, 5, 0, 0] := by decide +kernel
theorem actual_seats : adjust (linkedAll 2 districts2024) = [14, 18, 12, 2, 0, 0] := by decide +kernel
theorem actual_noTie : noTie (linkedAll 2 districts2024) = true := by decide +kernel

-- one 국민의힘 district instead won by a candidate not nominated by a seat-allocating party: PPP 90 -> 89, I 2 -> 3
def districtsPPPlost : List Nat := [0, 0, 0, 1, 161, 89]
theorem pppLost_linked : linkedAll 3 districtsPPPlost = [43, 60, 39, 5, 0, 0] := by decide +kernel
theorem pppLost_seats : adjust (linkedAll 3 districtsPPPlost) = [13, 19, 12, 2, 0, 0] := by decide +kernel
theorem pppLost_noTie : noTie (linkedAll 3 districtsPPPlost) = true := by decide +kernel

/-- The 국민의힘 + 국민의미래 total is unchanged (90 + 18 = 89 + 19 = 108) while 더불어민주연합,
    whose votes and districts are unchanged, loses a seat (14 -> 13). -/
theorem ppp_bloc_whole_du_pays :
   
    (adjust (linkedAll 2 districts2024))[1]! + 90 = 108 ∧
    (adjust (linkedAll 3 districtsPPPlost))[1]! + 89 = 108 ∧
    (adjust (linkedAll 2 districts2024))[0]! = 14 ∧
    (adjust (linkedAll 3 districtsPPPlost))[0]! = 13 := by decide +kernel

-- the same for a 더불어민주당 district: DP 161 -> 160, I 2 -> 3: the DP camp loses the district AND a PR seat
def districtsDPlost : List Nat := [0, 0, 0, 1, 160, 90]
theorem dpLost_seats : adjust (linkedAll 3 districtsDPlost) = [13, 19, 12, 2, 0, 0] := by decide +kernel

-- the trigger is the base (300 - I) alone: with I = 3 and the 2024 districts of every allocating party
-- unchanged, the linked seats of DU and JK fall by rounding (43.45 and 39.47)
theorem base_trigger : linkedAll 3 districts2024 = [43, 60, 39, 5, 0, 0] := by decide +kernel

-- the reverse direction is inert: the actual X winners turned into DP or PPP winners (I = 1 or 0) change nothing
theorem inert_I1 : adjust (linkedAll 1 [0, 0, 0, 1, 162, 90]) = [14, 18, 12, 2, 0, 0] := by decide +kernel
theorem inert_I0 : adjust (linkedAll 0 [0, 0, 0, 1, 162, 91]) = [14, 18, 12, 2, 0, 0] := by decide +kernel
#print axioms ppp_bloc_whole_du_pays
#print axioms base_trigger
#print axioms inert_I0
