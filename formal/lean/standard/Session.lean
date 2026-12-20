import UseD
import SelectE
namespace RuleSpan.Session
open Lex Editor

structure View where
  raw : Text
  cached : List Fact

structure Request where
  a : Point
  b : Point
  old : Text
  put : Text

def active (s : Text) (e : Request) (t : Text) :=
  ∃ l r, s = l ++ e.old ++ r ∧ along l = e.a ∧ along (l ++ e.old) = e.b ∧ t = l ++ e.put ++ r

def ok (D : Book) (x : View) := Exact x.cached D x.raw

def init (D : Book) (s : Text) : View := ⟨s,findAll D s⟩

def edit (D : Book) (x : View) (e : Request) : Option View := do
  let (l,_) ← splitAt? x.raw e.a
  let (u,r) ← splitAt? x.raw e.b
  if l ++ e.old = u then
    some ⟨l ++ e.put ++ r, patch D l e.old e.put r x.cached⟩
  else none

theorem opens (D s) : ok D (init D s) := (lex01 D s).1

theorem accepted (D x e t) : ((edit D x e).map View.raw = some t) ↔ active x.raw e t := by
  constructor
  · cases h : splitAt? x.raw e.a with
    | none => simp [edit,h]
    | some lr =>
      obtain ⟨l,tail⟩ := lr
      cases k : splitAt? x.raw e.b with
      | none => simp [edit,h,k]
      | some ur =>
        obtain ⟨u,r⟩ := ur
        obtain ⟨hs,hp⟩ := (inv ..).mp h
        obtain ⟨ht,hq⟩ := (inv ..).mp k
        by_cases g : l ++ e.old = u
        · subst u; simp [edit,h,k]; intro w
          exact ⟨l,r,ht,hp,hq,by simpa using w.symm⟩
        · simp [edit,h,k,g]
  · rintro ⟨l,r,hs,hp,hq,rfl⟩
    have h := (inv x.raw e.a l (e.old ++ r)).mpr ⟨by rw [hs,List.append_assoc],hp⟩
    have k := (inv ..).mpr ⟨hs,hq⟩
    simp [edit,h,k]

theorem preserve {D x e y} (u : ok D x) (v : edit D x e = some y) : ok D y := by
  cases h : splitAt? x.raw e.a with
  | none => simp [edit,h] at v
  | some lr =>
    obtain ⟨l,tail⟩ := lr
    cases k : splitAt? x.raw e.b with
    | none => simp [edit,h,k] at v
    | some ur =>
      obtain ⟨w,r⟩ := ur
      by_cases g : l ++ e.old = w
      · subst w; simp [edit,h,k] at v
        subst y
        have z := ((inv ..).mp k).1
        unfold ok at u
        rw [z] at u
        simpa [ok] using (lex02 D l _ e.put _ _ u)
      · simp [edit,h,k,g] at v

def applyTrace (D : Book) (x : View) : List Request → Option View
| [] => some x
| e::es => (edit D x e).bind fun y => applyTrace D y es

def chain (s : Text) : List Request → Text → Prop
| [], t => s = t
| e::es, t => ∃ m, active s e m ∧ chain m es t

theorem checked (D x es t) : (applyTrace D x es).map View.raw = some t ↔ chain x.raw es t := by
  induction es generalizing x with
  | nil => simp [applyTrace,chain]
  | cons e es ih =>
    simp only [applyTrace,chain,← accepted D x e]
    cases h : edit D x e <;> simp [ih]

theorem ready {D x es y} (u : ok D x) (v : applyTrace D x es = some y) : ok D y := by
  induction es generalizing x with
  | nil => simp [applyTrace] at v; exact v ▸ u
  | cons e es ih =>
    cases h : edit D x e with
    | none => simp [applyTrace,h] at v
    | some z =>
      simp [applyTrace,h] at v
      exact ih (preserve u h) v

#print axioms checked
#print axioms ready
end RuleSpan.Session
