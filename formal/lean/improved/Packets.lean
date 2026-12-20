import Numbering
import Bounds
import Calendar
import Week

def Numbering.packet (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | _::_::_ => b = true ↔ Numbering.deviation xs
  | _ => False

def Bounds.packet (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [l,u,s,t] => l < u ∧ s < t ∧ l < s ∧ (b = true ↔ Bounds.deviation (l,u,s,t))
  | _ => False

def Calendar.packet (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [y,m,d] => 0 ≤ y ∧ 0 ≤ m ∧ 0 ≤ d ∧
     (b = true ↔ Calendar.deviation (y.toNat,m.toNat,d.toNat))
  | _ => False

def Week.packet (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [y,m,d,w] => 1 ≤ y ∧ 1 ≤ m ∧ 1 ≤ d ∧ 0 ≤ w ∧
    ¬Calendar.deviation (y.toNat,m.toNat,d.toNat) ∧
    ∃ hw : w.toNat < 7, (b = true ↔ Week.deviation (y.toNat,m.toNat,d.toNat,⟨w.toNat,hw⟩))
  | _ => False
