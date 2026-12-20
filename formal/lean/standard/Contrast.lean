import Driver
open RuleSpan RuleSpan.Session RuleSpan.Compare RuleSpan.Lex
namespace Contrast
-- One key shadows the other in the single-layer display but not in the literal semantics.
def pair : Book := [⟨['x'],⟨0,1,.inclusive⟩⟩,⟨['x','y'],⟨1,1,.inclusive⟩⟩]
def add : List Request := [⟨⟨0,0⟩,⟨0,0⟩,[],['x','y']⟩]
def h : Hit := ⟨⟨0,0⟩,⟨2,2⟩,⟨1,1,.inclusive⟩⟩
def w : Poll := ⟨0,1⟩
def r : Review := ⟨['x','y'],some (w,h),none⟩
theorem unsafePair : safe pair = false := by decide
theorem bad : ¬ verifyTrace pair [] add := by
  have p : inspect pair [] add = some r := by rfl
  have e : h ∉ emit origin (paint pair r.after) := by decide
  intro u
  exact e (u.2 r p).1.2.1.2.2.1

-- Dictionary safety is sufficient and cannot simply be dropped, but not
-- necessary on particular text. An empty-key entry is never an occurrence.
def small : Book := pair.tail
theorem good : safe small = true := by decide
theorem live : inspect small [] add = some r := by rfl
theorem recovered : safeReport small [] add r := sound good live

-- A stale view would break detection: invalidate old text even at valid cuts.
def stale : List Request := add ++ [⟨⟨0,0⟩,⟨0,2⟩,['y','x'],[]⟩]
theorem rejects : ¬ ∃ t, chain [] stale t := (refuse good _ _).mp (by rfl)
#print axioms bad
#print axioms recovered
#print axioms rejects
end Contrast
