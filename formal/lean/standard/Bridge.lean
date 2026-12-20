import Crossing
import Balance
namespace Packed
open Calibrate

structure Planes where
  unit : Nat
  side : Nat
  masks : List Nat
  personGap : Nat
  tickGap : Nat

def Column.ok (c : Column) (k : Nat) : Bool :=
  decide (c.left.length = k ∧ c.right.length = k ∧ c.right.sum ≤ c.cut ∧ 2+2*(c.left.sum+c.cut) < half)

def verify (v t : Column) (p : Planes) : Bool :=
  let k := p.masks.length
  let n := 2^(k+1)
  let u := p.unit
  v.ok k && t.ok k && decide (u = (1 ||| prev n u)) &&
  chain n u (columnPack u p.side p.masks v) p.personGap 1 &&
  chain n u (columnPack u p.side p.masks t) p.tickGap 0

def raw (v : Column) := (v.left ++ v.right).map Int.ofNat

theorem sel (l : Mask) (l' : List Nat) (r : Mask) (r' : List Nat) (h : l.length = l'.length) :
    selected (l ++ r) ((l' ++ r').map Int.ofNat) = (value l l' : Int) + value r r' := by
  induction l generalizing l' with
  | nil =>
    cases l' with
    | cons => simp at h
    | nil =>
      simp only [List.nil_append, value, Int.natCast_zero, Int.zero_add]
      induction r generalizing r' with
      | nil => simp [selected, value]
      | cons b bs ih => cases r' <;> cases b <;> simp [selected, value, ih]
  | cons b bs ih =>
    cases l' with
    | nil => simp at h
    | cons w ws =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      have h2 := ih ws h
      rw [List.map_append] at h2
      cases b <;> simp [selected, value, h2, Int.add_assoc]

theorem translate {l r : Mask} {v : Column} (h : l.length = v.left.length) :
    (v.cut : Int) ≤ selected (l ++ r) (raw v) ↔ cross v l r := by
  unfold raw cross
  rw [sel _ _ _ _ h]
  omega

theorem certify {v t : Column} {p : Planes} (yes : verify v t p) (m : Mask)
    (len : m.length = (raw v).length) :
    (v.cut : Int) ≤ selected m (raw v) ↔ (t.cut : Int) ≤ selected m (raw t) := by
  simp only [verify, Column.ok, Bool.and_eq_true, decide_eq_true_eq] at yes
  obtain ⟨⟨⟨⟨⟨vl,vr,va⟩,⟨tl,tr,ta⟩⟩,he⟩,pass⟩,weak⟩ := yes
  simp only [raw, List.length_map, List.length_append] at len
  let l := m.take p.masks.length
  let r := m.drop p.masks.length
  have ll : l.length = p.masks.length := by simp only [l,List.length_take]; omega
  have rl : r.length = p.masks.length := by simp only [r,List.length_drop]; omega
  have eq : l ++ r = m := List.take_append_drop _ _
  rw [←eq, translate (ll.trans vl.symm), translate (ll.trans tl.symm)]
  exact agree (repunit he) va ta rfl pass weak l r ll rl (rl.trans vr.symm) (rl.trans tr.symm)

end Packed
#print axioms Packed.certify
