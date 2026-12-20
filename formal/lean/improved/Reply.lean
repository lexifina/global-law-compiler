import Facts
open Page Facts
namespace Delivery

def fields (s : String) := (s.splitOn ",").mapM String.toInt?

def digits : List Bool → String
  | [] => ""
  | b::bs => String.singleton (if b then '1' else '0') ++ digits bs

-- Semantics of a list of CSV questions relative to Lean's decimal reader and
-- the four packet relations. No file, edition or extraction claim.
def valid (m : Mode) (qs : List String) (bs : List Bool) : Prop :=
  ∃ ps, qs.mapM fields = some ps ∧ ordered (relation m) ps bs

def contract (m : Mode) (qs : List String) : Page.Result String → Prop
  | .missing why => qs = [] ∧ why = "no-question"
  | .unfinished why => qs ≠ [] ∧ why = "packet" ∧ ¬∃ bs, valid m qs bs
  | .answered text => qs ≠ [] ∧ ∃ bs, valid m qs bs ∧ text = digits bs
end Delivery
