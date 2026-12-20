import Trace
namespace RuleSpan.Session
open Lex Editor Compare

abbrev Flag := Option (Poll × Hit)

def side (x y : View) : Option Flag :=
  match probeChange x y with
  | none => some none
  | some w => (pin y w).map fun h => some (w,h)

def spec (D : Book) (s t : Text) : Flag → Prop
  | none => ¬ ∃ w, changed D s t w
  | some (w,h) => first D s t w ∧ h.value.applies w.votes w.base = false ∧
      h ∈ emit origin (paint D t) ∧ evidence t h

theorem total {D x y} (u : ok D x) (v : ok D y) (c : clean D y.raw = true) :
    ∃ a, side x y = some a ∧ spec D x.raw y.raw a := by
  cases k : probeChange x y with
  | none => exact ⟨none,by simp [side,k], (noChange u v).mp k⟩
  | some w =>
    obtain ⟨h,g⟩ := detects u v k
    exact ⟨some (w,h),by simp [side,k,g],(atIff u v _).mp k,located c v g⟩

structure Review where
  after : Text
  lost : Flag
  gained : Flag

def inspect (D : Book) (s : Text) (es : List Request) : Option Review := do
  let x := init D s
  let y ← applyTrace D x es
  let l ← side x y
  let r ← side y x
  return ⟨y.raw,l,r⟩

def safeReport (D : Book) (s : Text) (es : List Request) (r : Review) :=
  chain s es r.after ∧ spec D s r.after r.lost ∧ spec D r.after s r.gained

-- If the book can overlap, the exact cache and detection still work;
-- only the connection to a lossless printed stream needs this premise.
theorem result {D} (a : safe D = true) (s es t) :
    chain s es t ↔ ∃ r, inspect D s es = some r ∧ r.after = t ∧ safeReport D s es r := by
  constructor
  · intro h
    have hc : chain (init D s).raw es t := h
    have k := (checked D _ _ _).mpr hc
    cases z : applyTrace D (init D s) es with
    | none => rw [z] at k; contradiction
    | some y =>
      rw [z] at k; simp only [Option.map_some,Option.some.injEq] at k
      subst t
      have u := opens D s
      have v := ready u z
      obtain ⟨l,hl,sl⟩ := total u v ((lex04 D).mp a _)
      obtain ⟨r,hr,sr⟩ := total v u ((lex04 D).mp a _)
      exact ⟨⟨_,l,r⟩,by simp [inspect,z,hl,hr],rfl,h,sl,sr⟩
  · rintro ⟨r,_,rfl,h,_⟩; exact h

theorem refuse {D} (a : safe D = true) (s es) :
    inspect D s es = none ↔ ¬ ∃ t, chain s es t := by
  constructor
  · rintro u ⟨t,h⟩
    obtain ⟨_,e,_⟩ := (result a ..).mp h
    rw [u] at e; contradiction
  · intro h; cases z : applyTrace D (init D s) es with
    | none => simp [inspect,z]
    | some y => exact False.elim (h ⟨y.raw,(checked D (init D s) es y.raw).mp (by rw [z];rfl)⟩)

theorem sound {D s es r} (a : safe D = true) (p : inspect D s es = some r) :
    safeReport D s es r := by
  have q : ∃ t, chain s es t := by
    apply Classical.byContradiction; intro n
    rw [(refuse a s es).mpr n] at p; contradiction
  obtain ⟨t,c⟩ := q
  obtain ⟨r',g,_,h⟩ := (result a _ _ _).mp c
  rw [Option.some.inj (p.symm.trans g)]; exact h

theorem invariant {D s es r} (a : safe D = true) (p : inspect D s es = some r) :
    r.lost = none ∧ r.gained = none ↔ ∀ w, valid w → (allows D s w ↔ allows D r.after w) := by
  obtain ⟨_,u,v⟩ := sound a p
  constructor
  · rintro ⟨hl,hr⟩ w b
    rw [hl,spec] at u; rw [hr,spec] at v
    exact ⟨fun m => Classical.byContradiction fun n => u ⟨w,b,m,n⟩,
           fun m => Classical.byContradiction fun n => v ⟨w,b,m,n⟩⟩
  · intro eq; constructor
    · cases g : r.lost with
      | none => rfl
      | some z =>
        obtain ⟨w,h⟩ := z
        rw [g,spec] at u
        obtain ⟨b,m,n⟩ := u.1.1
        exact False.elim (n ((eq w b).mp m))
    · cases g : r.gained with
      | none => rfl
      | some z =>
        obtain ⟨w,h⟩ := z
        rw [g,spec] at v
        obtain ⟨b,m,n⟩ := v.1.1
        exact False.elim (n ((eq w b).mpr m))

#print axioms result
#print axioms refuse
#print axioms sound
#print axioms invariant
end RuleSpan.Session
