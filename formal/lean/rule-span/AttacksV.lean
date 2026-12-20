import MaskProof
import AttacksS
namespace MaskAttacks
open RuleSpan SpanAttacks
-- M01: a single interior byte invalidates the full mark, not only at its start.
example : emit origin (mask [2] origin [A,B]) = [y] ∧
    emit origin (mask [2] origin [A,B]) ≠ [x,y] := by decide
-- M02: drop the requirement that a lost hit was ever in the stream.
example : y ∈ affected [A,B] [3] ∧ x ∉ emit origin (invalidate [B] [3]) ∧
    x ∉ affected [B] [3] := by decide
-- M03: subtract only cut addresses from the lookup.
example : atByte (invalidate [A,B] [1]) 0 = none ∧ atByte [A,B] 0 = some x ∧
    (0 : Nat) ∉ [1] := by decide
-- M04: require list equality rather than mutual coverage; multiplicity matters.
example : invalidate [A,B] [0,2] = invalidate [A,B] [1] ∧
    affected [A,B] [0,2] ≠ affected [A,B] [1] := by decide
-- M05: deduplicate bytes instead of hits.
example : lost [A,B] [0,1] = ((affected [A,B] [0,1]).eraseDups).length ∧
    lost [A,B] [0,1] ≠ ([0,1] : List Nat).eraseDups.length := by decide
-- M06: use literal address intersection, ignoring shared hits.
example : lost [A,B] [0,1,3] + lost [A,B] [0] = lost [A,B] [0] + lost [A,B] [1,3] ∧
    lost [A,B] [0,1,3] ≠ lost [A,B] [0] + lost [A,B] [1,3] := by decide
-- M07: covering the first failure does not suffice.
example : rejected [A,B] 1 2 = some x ∧ x ∈ affected [A,B] [1] ∧
    rejected (invalidate [A,B] [1]) 1 2 = some y ∧
    rejected (invalidate [A,B] [1,3]) 1 2 = none := by decide
-- M08: the absence of failing addressable tokens is insufficient even with unlimited cuts.
example : ¬∃ cuts, rejected (invalidate [E,A] cuts) 3 5 = none := by
  rw [mask08]; intro all
  have z := all g (by decide)
  exact (by decide : g.applies 3 5 ≠ true) z
example : rejected (invalidate [A] []) 3 5 = none := by decide
-- M09: off-by-one budget cut, both failing and exactly sufficient cases.
example : (¬∃ cuts : List Nat, cuts.length ≤ 1 ∧ rejected (invalidate [A,B] cuts) 1 2 = none) ∧
    (∃ cuts : List Nat, cuts.length ≤ 2 ∧ rejected (invalidate [A,B] cuts) 1 2 = none) := by
  rw [mask09,mask09]; decide
-- M10: actual earlier false draft. Include an empty failure's address and the next passing token is lost.
example : dropPositive [E,A] 3 5 = [] ∧ invalidate [E,A] [] = [E,A] ∧
    invalidate [E,A] (((emit origin [E,A]).filter fun h => !(h.value.applies 3 5)).map
       (fun h => h.lo.byte)) ≠ [E,A] := by decide
end MaskAttacks
