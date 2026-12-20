import Init
namespace Juris
variable {A : Type} [DecidableEq A]
def adj (p : A → A → Bool) : List A → Bool
  | a::b::xs => p a b || adj p (b::xs)
  | _ => false
def jumps (xs : List Int) := adj (fun a b => decide (b > a + 1)) xs
def doubled (xs : List A) := adj (fun a b => decide (a = b)) xs
end Juris
