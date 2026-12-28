import Nationality.Uncovered
/-! The exact set of births that no country of a set covers, for one country of birth and one pair of parents.
With those three facts fixed, `peCl` works out every part of a rule that depends on them alone; what is left
(`residual`) reads only marriage, fatherhood, descent, residence, registration and, for a few countries, where a parent
was born. `chkExact` compares the residual rules with a proposed set `G` on every combination of those facts, and is
sound and complete (`exact_iff`). `G` is a list of alternatives, each a list of facts `(country, fact, yes or no)`. -/
namespace Natl

abbrev Alts := List (List (Nat × Atom × Bool))

def InGap (G : Alts) (x : Case) : Prop := ∃ c ∈ G, ∀ l ∈ c, (AtomP l.1 x False l.2.1 ↔ l.2.2 = true)

/-- `G` says exactly which births in `b` to a mother `m` and a father `f` no country of `cs` covers. -/
def ExactGap (cs : List Country) (o : Opts) (b : Nat) (m f : PN) (G : Alts) : Prop :=
  ∀ x, WF x → (x.b = b ∧ x.m = m ∧ x.f = f) → (¬ Covered cs o x ↔ InGap G x)

def inGapB (G : Alts) (x : Case) : Bool := G.any fun c => c.all fun l => atomB l.1 x false l.2.1 == l.2.2

theorem inGap_iff (G : Alts) (x : Case) : inGapB G x = true ↔ InGap G x := by
  simp only [inGapB, InGap, List.any_eq_true, List.all_eq_true, beq_iff_eq]
  have e : ∀ l : Nat × Atom × Bool, atomB l.1 x false l.2.1 = l.2.2 ↔ (AtomP l.1 x False l.2.1 ↔ l.2.2 = true) := by
    intro l
    have h := atom_iff l.1 x false l.2.1
    simp only [Bool.false_eq_true] at h
    rw [← h]
    cases atomB l.1 x false l.2.1 <;> cases l.2.2 <;> simp
  simp only [e]

/-! Working out what the three fixed facts decide. -/

def peAtom (b : Nat) (m f : PN) (i : Nat) : Atom → Cl
  | .bornIn => if b == i then .tt else .ff
  | .mNat => if m == .nat i then .tt else .ff
  | .fNat => if f == .nat i then .tt else .ff
  | .mKnown => if m == .unknown then .ff else .tt
  | .fKnown => if f == .unknown then .ff else .tt
  | .mStateless => if m == .stateless then .tt else .ff
  | .fStateless => if f == .stateless then .tt else .ff
  | .foundling => if b == i && m == .unknown && f == .unknown then .tt else .ff
  | .mDescAbroad => if m == .nat i then .atom .mDescAbroad else .ff
  | .fDescAbroad => if f == .nat i then .atom .fDescAbroad else .ff
  | .mRes => if b == i then .atom .mRes else .ff
  | .fRes => if b == i then .atom .fRes else .ff
  | a => .atom a

def mkNeg : Cl → Cl
  | .tt => .ff
  | .ff => .tt
  | p => .neg p
def mkConj : Cl → Cl → Cl
  | .ff, _ => .ff
  | .tt, q => q
  | p, .ff => (fun _ => .ff) p
  | p, .tt => p
  | p, q => .conj p q
def mkDisj : Cl → Cl → Cl
  | .tt, _ => .tt
  | .ff, q => q
  | p, .tt => (fun _ => .tt) p
  | p, .ff => p
  | p, q => .disj p q

def peCl (b : Nat) (m f : PN) (i : Nat) : Cl → Cl
  | .atom a => peAtom b m f i a
  | .tt => .tt
  | .ff => .ff
  | .neg p => mkNeg (peCl b m f i p)
  | .conj p q => mkConj (peCl b m f i p) (peCl b m f i q)
  | .disj p q => mkDisj (peCl b m f i p) (peCl b m f i q)

theorem eval_mkNeg (i : Nat) (x : Case) (os : Bool) (p : Cl) : evalB i x os (mkNeg p) = !evalB i x os p := by
  cases p <;> simp [mkNeg, evalB]
theorem eval_mkConj (i : Nat) (x : Case) (os : Bool) (p q : Cl) :
    evalB i x os (mkConj p q) = (evalB i x os p && evalB i x os q) := by
  cases p <;> cases q <;> simp [mkConj, evalB]
theorem eval_mkDisj (i : Nat) (x : Case) (os : Bool) (p q : Cl) :
    evalB i x os (mkDisj p q) = (evalB i x os p || evalB i x os q) := by
  cases p <;> cases q <;> simp [mkDisj, evalB]

theorem eval_pe {b : Nat} {m f : PN} {x : Case} (h : x.b = b ∧ x.m = m ∧ x.f = f) (i : Nat) (os : Bool) (φ : Cl) :
    evalB i x os (peCl b m f i φ) = evalB i x os φ := by
  obtain ⟨rfl, rfl, rfl⟩ := h
  induction φ with
  | atom a => cases a <;> simp only [peCl, peAtom] <;> (try split) <;> simp_all [evalB, atomB]
  | tt => rfl
  | ff => rfl
  | neg p ih => simp [peCl, eval_mkNeg, evalB, ih]
  | conj p q ihp ihq => simp [peCl, eval_mkConj, evalB, ihp, ihq]
  | disj p q ihp ihq => simp [peCl, eval_mkDisj, evalB, ihp, ihq]

/-- What is left of the counted rules: country, safeguard or not, condition. Rules that cannot hold are dropped. -/
def residual (cs : List Country) (o : Opts) (b : Nat) (m f : PN) : List (Nat × Bool × Cl) :=
  cs.flatMap fun k => ((k.rules.filter (countsB o)).map fun r => (k.code, isSgB r, peCl b m f k.code r.cond)).filter
    fun r => !(r.2.2 == .ff)

def covR (R : List (Nat × Bool × Cl)) (x : Case) : Bool :=
  R.any (fun r => !r.2.1 && evalB r.1 x false r.2.2) || R.any fun r => r.2.1 && evalB r.1 x true r.2.2

theorem any_residual {b : Nat} {m f : PN} {x : Case} (h : x.b = b ∧ x.m = m ∧ x.f = f) (cs : List Country) (o : Opts)
    (s os : Bool) :
    (residual cs o b m f).any (fun r => (r.2.1 == s) && evalB r.1 x os r.2.2) =
      cs.any fun k => k.rules.any fun r => countsB o r && (isSgB r == s) && evalB k.code x os r.cond := by
  rw [Bool.eq_iff_iff]
  simp only [residual, List.any_flatMap, List.any_eq_true, List.any_filter, List.any_map, Function.comp,
    Bool.and_eq_true, eval_pe h]
  constructor
  · rintro ⟨k, hk, r, hr, hc, _, hs, he⟩; exact ⟨k, hk, r, hr, ⟨hc, hs⟩, he⟩
  · rintro ⟨k, hk, r, hr, ⟨hc, hs⟩, he⟩
    refine ⟨k, hk, r, hr, hc, ?_, hs, he⟩
    cases hp : peCl b m f k.code r.cond <;> try rfl
    rw [← eval_pe h, hp] at he; exact absurd he (by simp [evalB])

theorem covR_eq {b : Nat} {m f : PN} {x : Case} (h : x.b = b ∧ x.m = m ∧ x.f = f) (cs : List Country) (o : Opts) :
    covR (residual cs o b m f) x = coveredB cs o x := by
  have h1 := any_residual h cs o false false
  have h2 := any_residual h cs o true true
  simp only [beq_false, beq_true] at h1 h2
  unfold covR coveredB plainB
  rw [h1, h2]

/-! Only a few places of birth of the parents matter. -/

def placesR (a : Atom) (R : List (Nat × Bool × Cl)) (G : Alts) : List Nat :=
  ((R.filter fun r => mentionsB a r.2.2).map (·.1)) ++ ((G.flatten.filter fun l => l.2.1 == a).map (·.1))

def near (Dm Df : List Nat) (x : Case) : Case :=
  { x with pm := absCode Dm (maxL Dm + 1) x.pm, pf := absCode Df (maxL Df + 1) x.pf }

theorem fresh (D : List Nat) : maxL D + 1 ∉ D := fun h => by have := maxL_ge h; omega

theorem atom_near (Dm Df : List Nat) (x : Case) (i : Nat) (os : Bool) (a : Atom) (hm : a = .mBornX → i ∈ Dm)
    (hf : a = .fBornX → i ∈ Df) : atomB i (near Dm Df x) os a = atomB i x os a := by
  cases a <;> simp only [atomB, near]
  · have h := absCode_eq (c := x.pm) (hm rfl) (fresh Dm)
    by_cases e : x.pm = i
    · rw [h.mpr e, e]
    · have e' := fun c => e (h.mp c)
      simp [beq_eq_false_iff_ne.mpr e, beq_eq_false_iff_ne.mpr e']
  · have h := absCode_eq (c := x.pf) (hf rfl) (fresh Df)
    by_cases e : x.pf = i
    · rw [h.mpr e, e]
    · have e' := fun c => e (h.mp c)
      simp [beq_eq_false_iff_ne.mpr e, beq_eq_false_iff_ne.mpr e']

theorem eval_near (Dm Df : List Nat) (x : Case) (i : Nat) (os : Bool) (φ : Cl)
    (hm : mentionsB .mBornX φ = true → i ∈ Dm) (hf : mentionsB .fBornX φ = true → i ∈ Df) :
    evalB i (near Dm Df x) os φ = evalB i x os φ := by
  induction φ with
  | atom a => exact atom_near Dm Df x i os a (fun h => hm (by simp [mentionsB, h])) (fun h => hf (by simp [mentionsB, h]))
  | tt => rfl
  | ff => rfl
  | neg p ih => simp only [evalB]; rw [ih hm hf]
  | conj p q ihp ihq | disj p q ihp ihq =>
    simp only [mentionsB, Bool.or_eq_true] at hm hf
    simp only [evalB]
    rw [ihp (fun h => hm (.inl h)) (fun h => hf (.inl h)), ihq (fun h => hm (.inr h)) (fun h => hf (.inr h))]

theorem any_congr {α : Type} {l : List α} {p q : α → Bool} (h : ∀ a ∈ l, p a = q a) : l.any p = l.any q := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [List.any_cons]; rw [h a (.head _), ih fun b hb => h b (.tail _ hb)]

theorem all_congr {α : Type} {l : List α} {p q : α → Bool} (h : ∀ a ∈ l, p a = q a) : l.all p = l.all q := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [List.all_cons]; rw [h a (.head _), ih fun b hb => h b (.tail _ hb)]

theorem covR_near (R : List (Nat × Bool × Cl)) (G : Alts) (x : Case) :
    covR R (near (placesR .mBornX R G) (placesR .fBornX R G) x) = covR R x := by
  have e : ∀ r ∈ R, ∀ os, evalB r.1 (near (placesR .mBornX R G) (placesR .fBornX R G) x) os r.2.2 = evalB r.1 x os r.2.2 :=
    fun r hr os => eval_near _ _ x _ os _
      (fun h => List.mem_append_left _ (List.mem_map.mpr ⟨r, List.mem_filter.mpr ⟨hr, h⟩, rfl⟩))
      (fun h => List.mem_append_left _ (List.mem_map.mpr ⟨r, List.mem_filter.mpr ⟨hr, h⟩, rfl⟩))
  unfold covR
  rw [any_congr fun r hr => by rw [e r hr], any_congr (l := R) (p := fun r => r.2.1 && _) fun r hr => by rw [e r hr]]

theorem inGapB_near (R : List (Nat × Bool × Cl)) (G : Alts) (x : Case) :
    inGapB G (near (placesR .mBornX R G) (placesR .fBornX R G) x) = inGapB G x := by
  unfold inGapB
  refine any_congr fun c hc => all_congr fun l hl => ?_
  have hG : l ∈ G.flatten := List.mem_flatten.mpr ⟨c, hc, hl⟩
  rw [atom_near (placesR .mBornX R G) (placesR .fBornX R G) x l.1 false l.2.1
    (fun h => List.mem_append_right _ (List.mem_map.mpr ⟨l, List.mem_filter.mpr ⟨hG, by simp [h]⟩, rfl⟩))
    (fun h => List.mem_append_right _ (List.mem_map.mpr ⟨l, List.mem_filter.mpr ⟨hG, by simp [h]⟩, rfl⟩))]

theorem wfB_near (Dm Df : List Nat) (x : Case) : wfB (near Dm Df x) = wfB x := rfl

/-! The check. -/

def both (p : Bool → Bool) : Bool := p false && p true
theorem both_iff (p : Bool → Bool) : both p = true ↔ ∀ b, p b = true := by
  simp only [both, Bool.and_eq_true]
  exact ⟨fun h b => match b with | false => h.1 | true => h.2, fun h => ⟨h _, h _⟩⟩

/-- The residual rules and `G` disagree on no birth that can happen. -/
def agree (R : List (Nat × Bool × Cl)) (b : Nat) (m f : PN) (G : Alts) : Bool :=
  (placesR .mBornX R G ++ [maxL (placesR .mBornX R G) + 1]).all fun pm =>
  (placesR .fBornX R G ++ [maxL (placesR .fBornX R G) + 1]).all fun pf =>
  both fun a1 => both fun a2 => both fun a3 => both fun a4 => both fun a5 => both fun a6 => both fun a7 =>
    !wfB ⟨m, f, b, pm, pf, a1, a2, a3, a4, a5, a6, a7⟩ ||
      (covR R ⟨m, f, b, pm, pf, a1, a2, a3, a4, a5, a6, a7⟩ != inGapB G ⟨m, f, b, pm, pf, a1, a2, a3, a4, a5, a6, a7⟩)

def chkExact (cs : List Country) (o : Opts) (b : Nat) (m f : PN) (G : Alts) : Bool := agree (residual cs o b m f) b m f G

theorem agree_iff (R : List (Nat × Bool × Cl)) (b : Nat) (m f : PN) (G : Alts) :
    agree R b m f G = true ↔ ∀ x, WF x → (x.b = b ∧ x.m = m ∧ x.f = f) → (covR R x = false ↔ inGapB G x = true) := by
  have e : ∀ x : Case, (!wfB x || (covR R x != inGapB G x)) = true ↔ (WF x → (covR R x = false ↔ inGapB G x = true)) := by
    intro x; rw [← wf_iff]
    cases wfB x <;> cases covR R x <;> cases inGapB G x <;> simp
  simp only [agree, both_iff, List.all_eq_true, e]
  constructor
  · intro h x hw hx
    rw [← covR_near R G x, ← inGapB_near R G x]
    have hw' : WF (near (placesR .mBornX R G) (placesR .fBornX R G) x) := by rw [← wf_iff, wfB_near, wf_iff]; exact hw
    obtain ⟨m', f', b', pm, pf, a1, a2, a3, a4, a5, a6, a7⟩ := x
    obtain ⟨rfl, rfl, rfl⟩ := hx
    exact h _ (absCode_mem _ _ pm) _ (absCode_mem _ _ pf) a1 a2 a3 a4 a5 a6 a7 hw'
  · intro h pm _ pf _ a1 a2 a3 a4 a5 a6 a7 hw
    exact h _ hw ⟨rfl, rfl, rfl⟩

/-- The check answers yes exactly when `G` is the exact set. -/
theorem exact_iff (cs : List Country) (o : Opts) (b : Nat) (m f : PN) (G : Alts) :
    chkExact cs o b m f G = true ↔ ExactGap cs o b m f G := by
  unfold chkExact ExactGap
  rw [agree_iff]
  refine forall_congr' fun x => forall_congr' fun _ => forall_congr' fun hx => ?_
  rw [covR_eq hx, inGap_iff, ← covered_iff, Bool.not_eq_true]

theorem exactGap {cs : List Country} {o : Opts} {b : Nat} {m f : PN} {G : Alts} (h : chkExact cs o b m f G = true) :
    ExactGap cs o b m f G := (exact_iff _ _ _ _ _ _).mp h

/-- A birth in the exact set is one that no country covers. -/
theorem ExactGap.uncovered {cs : List Country} {o : Opts} {b : Nat} {m f : PN} {G : Alts} (h : ExactGap cs o b m f G)
    {x : Case} (hx : (wfB x && (decide (x.b = b ∧ x.m = m ∧ x.f = f) && inGapB G x)) = true) :
    Uncovered cs o b m f x := by
  rw [Bool.and_eq_true, Bool.and_eq_true, decide_eq_true_eq, wf_iff, inGap_iff] at hx
  exact ⟨hx.1, hx.2.1, (h x hx.1 hx.2.1).mpr hx.2.2⟩

/-- An empty alternative: every birth in `b` to these parents is without a nationality. -/
theorem ExactGap.all {cs : List Country} {o : Opts} {b : Nat} {m f : PN} (h : ExactGap cs o b m f [[]]) (x : Case)
    (hw : WF x) (hx : x.b = b ∧ x.m = m ∧ x.f = f) : ¬ Covered cs o x :=
  (h x hw hx).mpr ⟨[], .head _, fun _ hl => nomatch hl⟩

end Natl
