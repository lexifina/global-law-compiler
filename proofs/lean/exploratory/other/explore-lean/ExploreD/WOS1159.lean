-- proof-id: pf-529fdd96a90d
import Cases.HoldingGroups
/-! Companies Act 2006 (UK), s.1159(1)-(2) and Schedule 6 paras 8-10: fixed points of "subsidiary" and "wholly-owned
subsidiary". The model, with the words quoted at each rule, and the proofs are in
`proofs/lean/lib/Cases/HoldingGroups.lean`; this file states the results. -/
namespace ExD.WOS
open Cases.HoldingGroups
variable {E : Type} (isCo : E → Prop) (mem : E → E → Prop) (P : E)

theorem lfp_fix : IsFix isCo mem P (lfp isCo mem P) := by
  first | exact Cases.HoldingGroups.lfp_fix | (apply Cases.HoldingGroups.lfp_fix <;> assumption)

theorem gfp_fix : IsFix isCo mem P (gfp isCo mem P) := by
  first | exact Cases.HoldingGroups.gfp_fix | (apply Cases.HoldingGroups.gfp_fix <;> assumption)

theorem lfp_least (S : E → Prop) (hS : IsFix isCo mem P S) :
    ∀ x, lfp isCo mem P x → S x := by
  first | exact Cases.HoldingGroups.lfp_least | (apply Cases.HoldingGroups.lfp_least <;> assumption)

theorem gfp_greatest (S : E → Prop) (hS : IsFix isCo mem P S) :
    ∀ x, S x → gfp isCo mem P x := by
  first | exact Cases.HoldingGroups.gfp_greatest | (apply Cases.HoldingGroups.gfp_greatest <;> assumption)

theorem lfp_iff_grounded (x : E) : lfp isCo mem P x ↔ Grounded isCo mem P x := by
  first | exact Cases.HoldingGroups.lfp_iff_grounded | (apply Cases.HoldingGroups.lfp_iff_grounded <;> assumption)

/-- Companies that support each other in a cycle avoiding P are never in the least fixed point. -/
theorem cyclic_not_lfp (R : E → Prop) (hR : ∀ V, R V → ∃ W, R W ∧ mem V W ∧ W ≠ P) :
    ∀ x, lfp isCo mem P x → ¬ R x := by
  first | exact Cases.HoldingGroups.cyclic_not_lfp | (apply Cases.HoldingGroups.cyclic_not_lfp <;> assumption)

/-- A set of companies closed under "members other than P" lies in the greatest fixed point. -/
theorem closed_gfp (R : E → Prop) (hR : ∀ V, R V → F isCo mem P R V) :
    ∀ x, R x → gfp isCo mem P x := by
  first | exact Cases.HoldingGroups.closed_gfp | (apply Cases.HoldingGroups.closed_gfp <;> assumption)

/-- Exact description of the greatest fixed point: U is a wholly-owned subsidiary of P on the
co-inductive reading iff every entity reachable from U through members, without passing
through P, is a company. -/
theorem gfp_iff (U : E) :
    gfp isCo mem P U ↔ (U ≠ P ∧ ∀ X, Reach mem P U X → X ≠ P → isCo X) := by
  first | exact Cases.HoldingGroups.gfp_iff | (apply Cases.HoldingGroups.gfp_iff <;> assumption)

/-- Exact condition for the words to fix a single meaning (any ownership structure, no finiteness
needed): s.1159(2) has exactly one fixed point for P iff no nonempty set of companies, all inside
the co-inductive extension, supports itself through holdings in one another (avoiding P). -/
theorem unique_iff :
    (∀ x, lfp isCo mem P x ↔ gfp isCo mem P x) ↔
      ¬ ∃ R : E → Prop, (∃ x, R x) ∧ (∀ V, R V → gfp isCo mem P V) ∧
        (∀ V, R V → ∃ W, R W ∧ mem V W ∧ W ≠ P) := by
  first | exact Cases.HoldingGroups.unique_iff | (apply Cases.HoldingGroups.unique_iff <;> assumption)

/-- Theorem 1 (cross-held group, any universe). P's group: companies A and B; every member of A
is P or B, every member of B is P or A, and A and B hold shares in each other. Then A and B are
wholly-owned subsidiaries of P on the co-inductive reading and are not on the inductive reading. -/
theorem cross_held_pair {E : Type} (isCo : E → Prop) (mem : E → E → Prop) (P A B : E)
    (hA : isCo A) (hB : isCo B) (hAP : A ≠ P) (hBP : B ≠ P)
    (mA : ∀ X, mem A X → X = P ∨ X = B) (mB : ∀ X, mem B X → X = P ∨ X = A)
    (hAB : mem A B) (hBA : mem B A) :
    (gfp isCo mem P A ∧ gfp isCo mem P B) ∧ (¬ lfp isCo mem P A ∧ ¬ lfp isCo mem P B) := by
  first | exact Cases.HoldingGroups.cross_held_pair | (apply Cases.HoldingGroups.cross_held_pair <;> assumption)

/-- Theorem 2 (self-held ring, any universe, any P). Three companies X, Y, Z, each with no
members except the other two. For EVERY entity P outside the ring, X is a wholly-owned
subsidiary of P on the co-inductive reading, and of no P on the inductive reading. -/
theorem ring_belongs_to_everyone {E : Type} (isCo : E → Prop) (mem : E → E → Prop)
    (X Y Z : E) (hX : isCo X) (hY : isCo Y) (hZ : isCo Z)
    (mX : ∀ W, mem X W → W = Y ∨ W = Z) (mY : ∀ W, mem Y W → W = X ∨ W = Z)
    (mZ : ∀ W, mem Z W → W = X ∨ W = Y) (hXY : mem X Y) (hYZ : mem Y Z) (hZX : mem Z X) :
    ∀ P : E, P ≠ X → P ≠ Y → P ≠ Z → gfp isCo mem P X ∧ ¬ lfp isCo mem P X := by
  first | exact Cases.HoldingGroups.ring_belongs_to_everyone | (apply Cases.HoldingGroups.ring_belongs_to_everyone <;> assumption)

/-- For every p with 50 < p < 100: (i) rel0 is a fixed point; (ii) every relation's image
contains rel0, so every fixed point contains rel0; hence rel0 is the least fixed point:
A and B are subsidiaries of P only, neither of the other (s.136 does not bite).
(iii) the total relation is also a fixed point: on the co-inductive reading every company is a
subsidiary of every other, so the cross-holdings would fall under s.136. -/
theorem sub_fixpoints :
    ∀ p, p < 100 → 50 < p →
      stepMask p rel0 = rel0 ∧ (∀ m, m < 512 → stepMask p m &&& rel0 = rel0) ∧
      stepMask p total = total := by
  first | exact Cases.HoldingGroups.sub_fixpoints | (apply Cases.HoldingGroups.sub_fixpoints <;> assumption)

theorem allOK_true : allOK = true := by
  first | exact Cases.HoldingGroups.allOK_true | (apply Cases.HoldingGroups.allOK_true <;> assumption)

/-- Control: at 50 per cent P has no majority of its own and no company is a subsidiary of another. -/
theorem half_control : stepMask 50 0 = 0 := by
  first | exact Cases.HoldingGroups.half_control | (apply Cases.HoldingGroups.half_control <;> assumption)

end ExD.WOS

#print axioms ExD.WOS.lfp_fix
#print axioms ExD.WOS.gfp_fix
#print axioms ExD.WOS.lfp_least
#print axioms ExD.WOS.gfp_greatest
#print axioms ExD.WOS.lfp_iff_grounded
#print axioms ExD.WOS.cyclic_not_lfp
#print axioms ExD.WOS.closed_gfp
#print axioms ExD.WOS.gfp_iff
#print axioms ExD.WOS.unique_iff
#print axioms ExD.WOS.cross_held_pair
#print axioms ExD.WOS.ring_belongs_to_everyone
#print axioms ExD.WOS.sub_fixpoints
#print axioms ExD.WOS.allOK_true
#print axioms ExD.WOS.half_control
