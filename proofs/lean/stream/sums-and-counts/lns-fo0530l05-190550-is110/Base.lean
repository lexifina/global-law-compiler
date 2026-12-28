import Poll
namespace IS
-- 109 “Deila ... 1, 2, 3, 4 o.s.frv.”, “hæsta útkomutölu”, “hluta um röð”
-- Certify one legal prefix ending with all district seats awarded. At each
-- step compare next quotients by cross multiplication. Equality permits either.
def stepOK (a b i j : Nat) : List Bool → Bool
  | [] => true
  | true :: r => decide (a*(j+1) ≤ b*(i+1)) && stepOK a b i (j+1) r
  | false :: r => decide (b*(i+1) ≤ a*(j+1)) && stepOK a b (i+1) j r
def prefixOK (x : Poll) (d : D) (r : List Bool) :=
  (r.length == fixed d) && stepOK (x.votes d false) (x.votes d true) 0 0 r
-- Regular poll at the end of a four year term. Registration, signatures,
-- accurate particulars and no withdrawals fixed by construction (see evidence).
def sample : Poll := ⟨21,true,365,0,false,2028,4,90,37,4000,2,30,
  fun d _ => if d.val = 0 then 4000 else 16000, fun _ => 10, [2,4,8,16]⟩
def run (d : D) := (List.range (fixed d)).map fun i => i % 2 == 1
-- 31 “63 þjóðkjörnir þingmenn”; 9 adjustment schedule separate from district awards.
theorem admissible : ready sample = true ∧ (districts.map seats).sum = 63 ∧
    (districts.map adj).sum = 9 ∧
    districts.all (fun d => prefixOK sample d (run d)) = true := by decide +kernel
/-- Control: giving every district seat to one of two equal lists breaks the order of quotients. -/
theorem one_list_control : prefixOK sample 1 (List.replicate (fixed 1) false) = false := by decide +kernel
end IS
