-- proof-id: pf-58af9a23a5ab
/- No law is encoded here. Tests of the print-order evaluator on an invented provision ("1. +3", "1. x2"): it answers only for the
printed order. `swapped`, `proposed` and `incomplete` are the controls and must give no answer. -/
import Page
open Page
namespace Fixture
def edition : Edition := ⟨"fixture", "1", "demo-only"⟩
def a : Assumptions := ⟨edition, none, "synthetic", "two steps", .printed, "unchecked"⟩
def first : Span := ⟨"1.", 0, 5, "1. +3"⟩
def next : Span := ⟨"1.", 6, 11, "1. ×2"⟩
def p : Provision := ⟨edition,"a",[],⟨"test","fixture","none"⟩,⟨[first,next]⟩,[],[]⟩
def add : Step Nat := ⟨first, fun _ n => .answered (n+3)⟩
def twice : Step Nat := ⟨next, fun _ n => .answered (n*2)⟩
def correction : Assumptions := { a with reading := .proposed "second label" [(next,"2. ×2")] }
theorem printed : literalRun p a [add,twice] 1 = .answered 8 := rfl
theorem swapped : literalRun p a [twice,add] 1 = .missing "unbound print order or edition" := rfl
theorem proposed : literalRun p correction [add,twice] 1 = .missing "separate reading required" := rfl
theorem incomplete : literalRun p a [add] 1 = .missing "unbound print order or edition" := rfl
end Fixture
