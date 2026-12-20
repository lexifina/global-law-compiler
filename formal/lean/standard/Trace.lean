import Impact
import LinksE
namespace RuleSpan.Session
open Lex Editor Compare

def pin (y : View) (w : Poll) :=
  (y.cached.find? fun f => !(f.entry.label.applies w.votes w.base)).map (Fact.hit y.raw)

def evidence (s : Text) (h : Hit) :=
  (splitAt? s (locate s h.lo)).map (fun a => cursor a.1) = some h.lo ∧
  (splitAt? s (locate s h.hi)).map (fun a => cursor a.1) = some h.hi ∧
  select s (locate s h.lo) (locate s h.hi) = some (h.chars (String.ofList s)).toList

theorem detects {D x y w} (u : ok D x) (v : ok D y) (k : probeChange x y = some w) :
    ∃ h, pin y w = some h := by
  have bad := ((atIff u v w).mp k).1.2.2
  unfold pin
  cases g : y.cached.find? _ with
  | some f => exact ⟨_,rfl⟩
  | none =>
    refine False.elim (bad ?_)
    intro f hf
    have := List.find?_eq_none.mp g f ((v f).mpr hf)
    simpa using this

theorem located {D y w h} (c : clean D y.raw = true) (v : ok D y) (g : pin y w = some h) :
    h.value.applies w.votes w.base = false ∧ h ∈ emit origin (paint D y.raw) ∧ evidence y.raw h := by
  unfold pin at g
  cases f : y.cached.find? _ with
  | none => rw [f] at g; contradiction
  | some a =>
    rw [f] at g; simp only [Option.map_some,Option.some.injEq] at g
    subst h
    obtain ⟨pr,al⟩ := lex06 D _ c
    have pm := lex07 D _ al
    rw [pr,String.toList_ofList] at pm
    have e := pm.mem_iff (a := Fact.hit y.raw a) |>.mp (List.mem_map.mpr
      ⟨a,((lex01 D _).1 a).mpr ((v a).mp (List.mem_of_find?_eq_some f)), rfl⟩)
    refine ⟨?_,e,?_⟩
    · simpa [Fact.hit] using List.find?_some f
    · have s := edit05 _ _ e
      simp only [doc,pr,String.toList_ofList] at s
      exact s

#print axioms located
end RuleSpan.Session
