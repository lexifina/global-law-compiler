import PaintD
import CrossingD
import Consumer
open RuleSpan RuleSpan.Lex
namespace AttackD
def a : Entry := ⟨['à'],⟨1,2,.strict⟩⟩
def b : Entry := ⟨['à'],⟨1,2,.inclusive⟩⟩
def c : Entry := ⟨['à','β'],a.label⟩
def d : Entry := ⟨['à','à'],b.label⟩
def nilKey : Entry := ⟨[],a.label⟩
def x : Text := ['à','à','β']
-- D01: empty, duplicates, same spelling, overlaps, last start. Dropping dedup fails.
example : findAll [nilKey,a,a,b,c,d] x = [⟨0,a⟩,⟨0,b⟩,⟨0,d⟩,⟨1,a⟩,⟨1,b⟩,⟨1,c⟩] ∧
    ¬ (area [a,a] x 0 x.length).Nodup := by decide
-- D02: old membership necessary, both a missing fact and a surplus can survive.
example : ¬ Exact (patch [a] [] [] [] a.key []) [a] a.key ∧
    ¬ Exact (patch [a] [] [] [] [] [⟨0,a⟩]) [a] [] := by
  constructor
  · intro q; exact (by decide : (Fact.mk 0 a) ∉ patch [a] [] [] [] a.key [])
      ((q _).mpr (found.mp (by decide : (Fact.mk 0 a) ∈ findAll [a] a.key)))
  · intro q; have h := (q (Fact.mk 0 a)).mp (by decide)
    exact (by decide : Fact.mk 0 a ∉ findAll [a] []) (found.mpr h)
-- Losing the last start inside the window, shifting incorrectly.
example : patch [c,a] a.key [] ['β'] a.key [⟨0,a⟩,⟨1,a⟩] = [⟨0,c⟩,⟨0,a⟩,⟨2,a⟩] := by decide
-- D03a: if c need not be in the book, RHS fails but every c report stays false.
example : (∀ h : Fact, h.entry = c → h.atCp + 0 < a.key.length → ∀ u v : Text,
    h.real [] (a.key ++ u) ↔ h.real [] (a.key ++ v)) ∧
    (∃ i : Nat, i + 0 < a.key.length ∧ a.key.length < i + c.key.length ∧ (a.key.drop i <+: c.key)) := by
  exact ⟨fun _ _ _ _ _ => by simp [real_iff],0,by decide,by decide,⟨['β'],rfl⟩⟩
-- D04: omitting positive self-overlaps, offset zero conflicts or end adjacency.
example : !safe [d] ∧ !safe [a,b] ∧ !safe [c,a] ∧ safe [c,c,nilKey] ∧
    clean [a] d.key ∧ clean [d] d.key ∧ !clean [d] ['à','à','à'] := by decide
-- D05/06: dirty texts cannot have any aligned print. Cleanliness cannot be dropped.
example : ¬ (∃ ps, printText ps = String.ofList a.key ∧ aligned [a,b] ps) ∧
    ¬ aligned [a,b] (paint [a,b] a.key) := by
  refine ⟨fun p => (by decide : clean [a,b] a.key ≠ true) ((lex05 _ _).mpr p),?_⟩
  exact fun p => (by decide : clean [a,b] (printText (paint [a,b] a.key)).toList ≠ true) (disjoint p)
-- D07: removing alignment loses multiplicity; byte endpoints differ from scalars.
example : ¬ ((findAll [a] a.key).map (Fact.hit a.key)).Perm (emit origin [⟨"à",none⟩]) ∧
    (Fact.hit a.key ⟨0,a⟩).hi = ⟨1,2⟩ := by
  refine ⟨fun p => ?_,by decide⟩
  have := p.length_eq; exact (by decide : (findAll [a] a.key).length ≠ 0) (by rw [List.length_map] at this; exact this)
-- D08a: full suffix consumed, strict frontier, seam start excluded.
example : findAll [c] (a.key ++ ['β']) = [⟨0,c⟩] ∧ (Fact.mk 0 c).stop = a.key.length+1 ∧
    findAll [c] (a.key ++ c.key) = [⟨1,c⟩] := by decide
end AttackD
