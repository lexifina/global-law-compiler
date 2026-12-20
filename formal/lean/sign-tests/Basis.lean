import Std
namespace Contrast
variable {X T : Type}

/-- Greedy deletion. The tail need only witness distinctions not covered by a retained head. -/
def reduce (hit : X → T → Bool) (ts : List T) : List X → List X
  | [] => []
  | x :: xs =>
    if ts.all (fun t => !hit x t || xs.any (fun y => hit y t)) then
      reduce hit ts xs
    else x :: reduce hit (ts.filter fun t => !hit x t) xs

/-- All ordered pairs, including self comparisons. No independence or uniqueness assumed. -/
def basis (rules : List (X → Bool)) (xs : List X) : List X :=
  reduce (fun x p => p.1 x != p.2 x)
    (rules.flatMap fun f => rules.map fun g => (f,g)) xs
end Contrast
