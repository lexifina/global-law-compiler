-- proof-id: pf-cae62942001d
/-! German works councils: Works Constitution Act §§ 9 (B9), 15 (B15) and Election Regulation §§ 5, 15, 17 (W5, W15, W17).
101 to 200 employees elect seven members; the gender in the minority has a minimum number of seats; when an elected person
declines, the next person on the same list follows, of the same gender where the minimum would otherwise be missed.
Encoded: two lists of fourteen names, the seat formula, the correction for the minimum and the succession rule read word
for word ("named after them" on the list). `minor`: the names of the gender in the minority. Sections 5, 15 and 17 of the Election
Regulation were compared with the official text (gesetze-im-internet.de) on 23 December 2026. -/
-- Fixed-case check. A positions 1..14, B positions 101..114.
-- B9
private def seats (n : Nat) := if 101 ≤ n && n ≤ 200 then 7 else 0
-- W5
private def oneMinimum (a b m : Nat) : Bool :=
  decide (a > b ∧ b*m > a ∧ b*(m-1) < 2*a)
-- B15
private def protect (m : Nat) := decide (m >= 3) && oneMinimum 88 13 m
-- W15
private def rawB (a b m : Nat) : Nat :=
  (((List.range m).map (·+1)).filter fun i =>
    decide (i + ((List.range m).filter fun j => decide (a*i > b*(j+1))).length ≤ m)).length
private def names := (List.range 14).map (·+1) ++ (List.range 14).map (·+101)
private def initial (a b : Nat) (minor : List Nat) : List Nat :=
  let m := seats 101
  let t := rawB a b m
  let u := m-t
  let raw := names.filter fun x => if x < 100 then x ≤ u else x ≤ 100+t
  -- The two cases have a unique lowest winning quotient on B, local correction possible.
  if protect m && !(raw.any minor.contains) && (u == 0 || b*u < a*t) then
    match minor.find? (fun x => x > 100+t) with
    | some p => raw.erase (100+t) ++ [p]
    | none => raw
  else raw
-- W17
private def successorPool (w minor gone : List Nat) (r : Nat) :=
  let available := names.filter fun x => !(w.contains x || gone.contains x)
  let later := available.filter fun x => x/100 == r/100 && x > r
  if protect (seats 101) && minor.contains r && !((w.erase r).any minor.contains) then
    let localPool := later.filter minor.contains
    let other := available.filter fun x => x/100 != r/100 && minor.contains x
    if !localPool.isEmpty then localPool else if !other.isEmpty then other else later
  else later
private def refuse (w minor gone : List Nat) (r : Nat) :=
  w.erase r ++ (successorPool w minor gone r).take 1
private def history (minor : List Nat) (r t : Nat) :=
  refuse (refuse (initial 7 9 minor) minor [] r) minor [r] t

set_option maxRecDepth 4000
set_option maxHeartbeats 400000

-- glc-prov: sha256:b51df60ade49a2bd7f95f1be513a993017efa0936b01df56a8620e3250b053e6
theorem literal_vacancy :
    let w := initial 2 15 [114]
    w = [101,102,103,104,105,106,114] ∧
    successorPool w [114] [] 114 = [] ∧
    (names.filter fun x => x > 100 && !(w.contains x)) = [107,108,109,110,111,112,113] ∧
    (refuse w [114] [] 114).length < seats 101 := by decide +kernel

-- glc-prov: sha256:5abd3128cce93023b2f3db903a8e3e1e3198a8a2b1136429ee94f2611cb1128c
theorem timing_distinct :
    let m := [4,12,14,110,114]
    initial 7 9 m = [1,2,3,101,102,103,110] ∧
    111 ∈ history m 1 110 ∧ 111 ∉ history m 110 1 ∧
    114 ∈ history m 110 1 ∧ 114 ∉ history m 1 110 := by decide +kernel
/-- Exact form of `literal_vacancy`: with one candidate of the minority gender on list B, at place `p`, declining leaves
the seat with no successor exactly when that candidate stands last on the list. -/
theorem vacancy_iff : ∀ p ∈ (List.range 14).map (· + 101),
    successorPool (initial 2 15 [p]) [p] [] p = [] ↔ p = 114 := by decide +kernel

/-- Control for `timing_distinct`: with no gender to protect, the order of the two refusals makes no difference. -/
theorem timing_control : ∀ x ∈ names, x ∈ history [] 1 110 ↔ x ∈ history [] 110 1 := by decide +kernel
#print axioms literal_vacancy
#print axioms timing_distinct
