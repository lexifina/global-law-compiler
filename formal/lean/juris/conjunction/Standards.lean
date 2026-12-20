import Init
namespace Standards

/-- All times in elapsed whole units, common beginning and performance fixed.
    First speed threshold d (domestic), second i. First may be absent. -/
structure Ask where
  cap : Nat
  fast : Bool
  reverse : Bool
  le : Bool
  ge : Bool
  deriving Inhabited, Repr

def allowed (a : Ask) (d i : Nat) :=
  (a.le = true → d ≤ i) ∧ (a.ge = true → i ≤ d)

def localPass (a : Ask) (d x : Nat) := x ≤ a.cap ∧ (a.fast = true → x ≤ d)

def entails (a : Ask) (d i : Nat) := ∀ x : Nat,
  if a.reverse then x ≤ i → localPass a d x else localPass a d x → x ≤ i

/-- Question: is there any allowed reading in which the deduction fails? -/
def possible (a : Ask) : Prop := ∃ d i, allowed a d i ∧ ¬entails a d i

def check (a : Ask) : Bool := a.reverse || (decide (0 < a.cap) && !(a.fast && a.le))

/-- Pointwise comparison, holding the two standards fixed. -/
structure Input where
  ask : Ask
  d : Nat
  i : Nat
  deriving Inhabited, Repr

def respects (u : Input) := entails u.ask u.d u.i

def compareAt (u : Input) : Bool :=
  let top := if u.ask.fast then min u.ask.cap u.d else u.ask.cap
  if u.ask.reverse then decide (u.i ≤ top) else decide (top ≤ u.i)

end Standards
