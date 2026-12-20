import Init
namespace Juris
abbrev Band := Int × Int
def hit (p : Band) (x : Int) := p.1 ≤ x ∧ x ≤ p.2
def uncovered (d : Band) (ps : List Band) (x : Int) := hit d x ∧ ∀ p ∈ ps, ¬hit p x
def pivots (d : Band) (ps : List Band) := d.1 :: ps.map (fun p => p.2 + 1)
def miss (p : Band) (x : Int) := decide (p.2 < x ∨ x < p.1)
def gapTest (d : Band) (ps : List Band) :=
  (pivots d ps).any fun x => !miss d x && ps.all (fun p => miss p x)
def touch (p q : Band) := decide (max p.1 q.1 ≤ min p.2 q.2)
end Juris
