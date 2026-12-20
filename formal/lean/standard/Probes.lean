import Closed
open Council Calibrate Packed

/- Concrete kernel tests, not additional questions. Positive controls can have
   different encodings: no exact hash comparison to accepted certificates. -/
namespace Probes
set_option maxHeartbeats 3000000
set_option maxRecDepth 4000

def dual (rs : List Row) := checkDual people tests (10^5) 1078089 rs
def alter (f : Row → Row) : List Row := match table with
  | [] => []
  | x :: xs => f x :: xs

-- Real negative-certificate controls: baseline and reordering.
example : dual table := by decide +kernel
example : dual table.reverse := by decide +kernel
-- Missing cut, invented row category, wrong balancing constant, bad mask length,
-- one lost row, one altered weight, different scale.
example : checkDual people [] (10^5) 1078089 table = false := by decide +kernel
example : dual (alter fun r => {r with cut := (0,0)}) = false := by decide +kernel
example : checkDual people tests (10^5) 1078090 table = false := by decide +kernel
example : dual (alter fun r => {r with mask := r.mask.tail}) = false := by decide +kernel
example : dual table.tail = false := by decide +kernel
example : dual (alter fun r => {r with n := r.n+1}) = false := by decide +kernel
example : checkDual people tests (10^6) 1078089 table = false := by decide +kernel

-- Positive certificate on a tiny table including exact threshold ties, both sides in order.
-- left [5], right [2], cutoff 5: scores 2,7,11,12 (R complementary masks 0 then 1).
-- tags L0 R0 R1 L1.
def a : Column := ⟨[5],[2],5⟩
def b : Column := ⟨[4],[3],4⟩
def plan := fill a b 0x9 [0xc]
example : unpack 3 0x81 = 1 + (1 <<< 224) := by decide +kernel
example : unpack 3 0x66 = ((1 <<< 32) + (1 <<< 64)) * (1 + (1 <<< 128)) := by decide +kernel
example : verify a b plan := by decide +kernel
example : verify a b {plan with side := plan.side ||| 2} := by decide +kernel
example : verify a b {plan with side := plan.side ^^^ 1} = false := by decide +kernel
example : verify a b {plan with masks := []} = false := by decide +kernel
example : verify a b {plan with unit := 0} = false := by decide +kernel
example : verify a b {plan with unit := 1} = false := by decide +kernel
example : verify a b {plan with personGap := plan.personGap + 1} = false := by decide +kernel
example : verify a b {plan with tickGap := plan.tickGap - 1} = false := by decide +kernel
example : verify a b (fill a b 9 [8]) = false := by decide +kernel
example : verify a b (fill a b 9 [10]) = false := by decide +kernel
example : verify a b (fill a b 9 [15]) = false := by decide +kernel
-- Incorrect threshold (drops exact tie), freshly computed slack.
def bad : Column := {b with cut := 5}
example : verify a bad (fill a bad 9 [12]) = false := by decide +kernel
-- Underflow/overflow guards.
example : verify a {b with cut := 2} plan = false := by decide +kernel
example : verify {a with left := [half]} b plan = false := by decide +kernel
end Probes
