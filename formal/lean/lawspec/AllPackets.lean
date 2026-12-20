import Extra
import Packets
namespace Contract

def rawBand (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [l,u,s,t] => b = true ↔ Bounds.deviation (l,u,s,t)
  | _ => False

def packet (input : List Int) (b : Bool) : Prop :=
  match input with
  | 1::xs => Numbering.packet xs b
  | 2::xs => rawBand xs b
  | 3::xs => Extra.missing xs b
  | 4::xs => Extra.repeated xs b
  | 5::xs => Calendar.packet xs b
  | 6::xs => Extra.sum xs b
  | 7::xs => Extra.empty xs b
  | 8::xs => Extra.different xs b
  | 9::xs => Extra.endpoints xs b
  | 10::xs => Extra.unbalanced xs b
  | 11::xs => Week.packet xs b
  | 12::xs => Extra.paths xs b
  | 13::xs => Extra.differentLists xs b
  | 14::xs => Extra.alternatives xs b
  | 15::xs => Extra.halves xs b
  | _ => False
end Contract

def guardedBand (xs : List Int) : Option Bool :=
    match xs with
    | [a,b,c,d] => if a < b ∧ c < d ∧ a < c then vote (2 :: xs) else none
    | _ => none
