import Nationality.Prog
/-! Nationality at birth: proofs of the frozen claims C1-C7 (Meaning.lean) for the programs of
Prog.lean (17 Dec 2026). -/
namespace Natl

/-! Reflection: the Boolean program says what the Prop meaning says. -/

theorem atom_iff (i : Nat) (x : Case) (os : Bool) (a : Atom) :
    atomB i x os a = true ↔ AtomP i x (os = true) a := by
  cases a <;> simp [atomB, AtomP, and_assoc, Decidable.imp_iff_not_or]

theorem eval_iff (i : Nat) (x : Case) (os : Bool) (φ : Cl) :
    evalB i x os φ = true ↔ Holds i x (os = true) φ := by
  induction φ with
  | atom a => simp [evalB, Holds, atom_iff]
  | tt => simp [evalB, Holds]
  | ff => simp [evalB, Holds]
  | neg p ih => simp [evalB, Holds, ← ih]
  | conj p q ihp ihq => simp [evalB, Holds, ← ihp, ← ihq]
  | disj p q ihp ihq => simp [evalB, Holds, ← ihp, ← ihq]

theorem mentions_iff (a : Atom) (φ : Cl) : mentionsB a φ = true ↔ Mentions a φ := by
  induction φ with
  | atom b => simp [mentionsB, Mentions]
  | tt => simp [mentionsB, Mentions]
  | ff => simp [mentionsB, Mentions]
  | neg p ih => simp [mentionsB, Mentions, ih]
  | conj p q ihp ihq => simp [mentionsB, Mentions, ihp, ihq]
  | disj p q ihp ihq => simp [mentionsB, Mentions, ihp, ihq]

theorem isSg_iff (r : Rule) : isSgB r = true ↔ IsSg r := by
  simp [isSgB, IsSg, mentions_iff]

theorem isSg_false (r : Rule) : isSgB r = false ↔ ¬ IsSg r := by
  rw [← isSg_iff]; simp

theorem counts_iff (o : Opts) (r : Rule) : countsB o r = true ↔ Counts o r := by
  simp [countsB, Counts, isSg_false]

/-- A condition that does not speak of "otherwise stateless" does not depend on it. -/
theorem holds_os (i : Nat) (x : Case) (P Q : Prop) (φ : Cl) (h : ¬ Mentions .otherwise φ) :
    Holds i x P φ ↔ Holds i x Q φ := by
  induction φ with
  | atom a => cases a <;> simp_all [Holds, AtomP, Mentions]
  | tt => exact Iff.rfl
  | ff => exact Iff.rfl
  | neg p ih => simp only [Mentions] at h; simp only [Holds]; rw [ih h]
  | conj p q ihp ihq =>
    simp only [Mentions, not_or] at h; simp only [Holds]; rw [ihp h.1, ihq h.2]
  | disj p q ihp ihq =>
    simp only [Mentions, not_or] at h; simp only [Holds]; rw [ihp h.1, ihq h.2]

theorem plain_iff (cs : List Country) (o : Opts) (x : Case) :
    plainB cs o x = true ↔ Plain cs o x := by
  simp [plainB, Plain, List.any_eq_true, counts_iff, isSg_false, eval_iff, and_assoc]

theorem covered_iff (cs : List Country) (o : Opts) (x : Case) :
    coveredB cs o x = true ↔ Covered cs o x := by
  unfold coveredB
  rw [Bool.or_eq_true, plain_iff]
  constructor
  · intro h
    by_cases hp : Plain cs o x
    · obtain ⟨k, hk, r, hr, hc, hn, hh⟩ := hp
      exact ⟨k, hk, r, hr, hc, (holds_os _ _ _ _ _ (fun h => hn (Or.inr h))).mp hh⟩
    · rcases h with h | h
      · exact absurd h hp
      · obtain ⟨k, hk, h⟩ := List.any_eq_true.mp h
        obtain ⟨r, hr, h⟩ := List.any_eq_true.mp h
        simp only [Bool.and_eq_true] at h
        obtain ⟨⟨hc, _⟩, he⟩ := h
        refine ⟨k, hk, r, hr, (counts_iff o r).mp hc, ?_⟩
        have e : (¬ Plain cs o x) = (true = true) := propext ⟨fun _ => rfl, fun _ => hp⟩
        rw [e]; exact (eval_iff _ _ _ _).mp he
  · rintro ⟨k, hk, r, hr, hc, hh⟩
    by_cases hp : Plain cs o x
    · exact Or.inl hp
    · by_cases hs : IsSg r
      · refine Or.inr (List.any_eq_true.mpr ⟨k, hk, List.any_eq_true.mpr ⟨r, hr, ?_⟩⟩)
        have e : (¬ Plain cs o x) = (true = true) := propext ⟨fun _ => rfl, fun _ => hp⟩
        rw [e] at hh
        simp only [Bool.and_eq_true]
        exact ⟨⟨(counts_iff o r).mpr hc, (isSg_iff r).mpr hs⟩, (eval_iff _ _ _ _).mpr hh⟩
      · exact absurd ⟨k, hk, r, hr, hc, hs,
          (holds_os _ _ _ _ _ (fun h => hs (Or.inr h))).mp hh⟩ hp

theorem wf_iff (x : Case) : wfB x = true ↔ WF x := by
  obtain ⟨m, f, b, pm, pf, married, paternity, mDesc, fDesc, mRes, fRes, reg⟩ := x
  cases m <;> cases f <;> cases married <;> cases paternity <;> cases mDesc <;> cases fDesc <;>
    cases mRes <;> cases fRes <;> simp [wfB, WF]

/-! C1: sound and complete over the domain. -/

theorem mem_dom_wf {cs : List Country} {x : Case} (h : x ∈ dom cs) : WF x := by
  unfold dom at h
  simp only [List.mem_flatMap] at h
  obtain ⟨_, _, _, _, h⟩ := h
  unfold domSlice at h
  exact (wf_iff x).mp (List.mem_filter.mp h).2

theorem c1 : C1 dom check := by
  intro cs o x
  unfold check
  rw [List.mem_filter]
  constructor
  · rintro ⟨hd, hc⟩
    refine ⟨hd, mem_dom_wf hd, fun h => ?_⟩
    rw [← covered_iff] at h
    simp [h] at hc
  · rintro ⟨hd, _, hn⟩
    refine ⟨hd, ?_⟩
    cases h : coveredB cs o x
    · rfl
    · exact absurd ((covered_iff cs o x).mp h) hn

/-! The representative map. -/

theorem maxL_ge : ∀ {l : List Nat} {c : Nat}, c ∈ l → c ≤ maxL l
  | a :: l, c, h => by
    rcases List.mem_cons.mp h with rfl | h
    · exact Nat.le_max_left _ _
    · exact Nat.le_trans (maxL_ge h) (Nat.le_max_right _ _)

theorem other_not_mem (cs : List Country) : other cs ∉ codes cs := fun h => by
  have := maxL_ge h
  unfold other at this
  omega

theorem codesWith_sub {cs : List Country} {a : Atom} {c : Nat} (h : c ∈ codesWith cs a) :
    c ∈ codes cs := by
  unfold codesWith at h
  obtain ⟨k, hk, rfl⟩ := List.mem_map.mp h
  exact List.mem_map.mpr ⟨k, (List.mem_filter.mp hk).1, rfl⟩

theorem other_not_mem_with (cs : List Country) (a : Atom) : other cs ∉ codesWith cs a :=
  fun h => other_not_mem cs (codesWith_sub h)

theorem absCode_eq {D : List Nat} {o c i : Nat} (hi : i ∈ D) (ho : o ∉ D) :
    absCode D o c = i ↔ c = i := by
  unfold absCode
  split
  · exact Iff.rfl
  · rename_i hc
    constructor
    · intro h; subst h; exact absurd hi ho
    · intro h; subst h; exact absurd hi hc

theorem absPN_nat {D : List Nat} {o i : Nat} {p : PN} (hi : i ∈ D) (ho : o ∉ D) :
    absPN D o p = .nat i ↔ p = .nat i := by
  cases p <;> simp [absPN, absCode_eq hi ho]

theorem absPN_unknown {D : List Nat} {o : Nat} {p : PN} : absPN D o p = .unknown ↔ p = .unknown := by
  cases p <;> simp [absPN]

theorem absPN_stateless {D : List Nat} {o : Nat} {p : PN} :
    absPN D o p = .stateless ↔ p = .stateless := by
  cases p <;> simp [absPN]

/-- Every atom a country of the set reads has the same value on a case and on its representative. -/
theorem atom_abs (cs : List Country) (x : Case) (P : Prop) (k : Country) (hk : k ∈ cs)
    (r : Rule) (hr : r ∈ k.rules) (a : Atom) (hm : Mentions a r.cond) :
    (AtomP k.code x P a ↔ AtomP k.code (absCase cs x) P a) := by
  have hD : k.code ∈ codes cs := List.mem_map.mpr ⟨k, hk, rfl⟩
  have ho : other cs ∉ codes cs := other_not_mem cs
  have hK : mentionsK a k = true := List.any_eq_true.mpr ⟨r, hr, (mentions_iff a r.cond).mpr hm⟩
  have hrel : relevant cs a = true := List.any_eq_true.mpr ⟨k, hk, hK⟩
  have hW : k.code ∈ codesWith cs a := List.mem_map.mpr ⟨k, List.mem_filter.mpr ⟨hk, hK⟩, rfl⟩
  have hoW : other cs ∉ codesWith cs a := other_not_mem_with cs a
  cases a <;>
    simp [AtomP, absCase, absCode_eq hD ho, absCode_eq hW hoW, absPN_nat hD ho, absPN_unknown,
      absPN_stateless, relMarried, relMDesc, relFDesc, hrel]

theorem holds_congr (i : Nat) (x y : Case) (P : Prop) (φ : Cl)
    (h : ∀ a, Mentions a φ → (AtomP i x P a ↔ AtomP i y P a)) :
    Holds i x P φ ↔ Holds i y P φ := by
  induction φ with
  | atom a => exact h a (by simp [Mentions])
  | tt => exact Iff.rfl
  | ff => exact Iff.rfl
  | neg p ih => simp only [Holds]; rw [ih (fun a ha => h a ha)]
  | conj p q ihp ihq =>
    simp only [Holds]
    rw [ihp (fun a ha => h a (Or.inl ha)), ihq (fun a ha => h a (Or.inr ha))]
  | disj p q ihp ihq =>
    simp only [Holds]
    rw [ihp (fun a ha => h a (Or.inl ha)), ihq (fun a ha => h a (Or.inr ha))]

theorem holds_abs (cs : List Country) (x : Case) (P : Prop) (k : Country) (hk : k ∈ cs)
    (r : Rule) (hr : r ∈ k.rules) :
    Holds k.code x P r.cond ↔ Holds k.code (absCase cs x) P r.cond :=
  holds_congr _ _ _ _ _ (fun a ha => atom_abs cs x P k hk r hr a ha)

theorem plain_abs (cs : List Country) (o : Opts) (x : Case) :
    Plain cs o x ↔ Plain cs o (absCase cs x) := by
  constructor
  · rintro ⟨k, hk, r, hr, hc, hn, hh⟩
    exact ⟨k, hk, r, hr, hc, hn, (holds_abs cs x False k hk r hr).mp hh⟩
  · rintro ⟨k, hk, r, hr, hc, hn, hh⟩
    exact ⟨k, hk, r, hr, hc, hn, (holds_abs cs x False k hk r hr).mpr hh⟩

theorem covered_abs (cs : List Country) (o : Opts) (x : Case) :
    Covered cs o x ↔ Covered cs o (absCase cs x) := by
  have hp : (¬ Plain cs o x) = (¬ Plain cs o (absCase cs x)) := by rw [plain_abs cs o x]
  constructor
  · rintro ⟨k, hk, r, hr, hc, hh⟩
    refine ⟨k, hk, r, hr, hc, ?_⟩
    rw [← hp]; exact (holds_abs cs x _ k hk r hr).mp hh
  · rintro ⟨k, hk, r, hr, hc, hh⟩
    refine ⟨k, hk, r, hr, hc, ?_⟩
    rw [hp] at *; exact (holds_abs cs x _ k hk r hr).mpr hh

theorem wf_abs (cs : List Country) (x : Case) (h : WF x) : WF (absCase cs x) := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := h
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp only [absCase, Bool.and_eq_true]
  · rintro ⟨hm, _⟩
    obtain ⟨a, b, c⟩ := h1 hm
    exact ⟨by rwa [Ne, absPN_unknown], by rwa [Ne, absPN_unknown], by simp [c]⟩
  · rintro ⟨hp, _⟩
    rw [Ne, absPN_unknown]; exact h2 hp
  · rintro ⟨hd, _⟩
    obtain ⟨c, hc⟩ := h3 hd
    exact ⟨absCode (codes cs) (other cs) c, by simp [hc, absPN]⟩
  · rintro ⟨hd, _⟩
    obtain ⟨c, hc⟩ := h4 hd
    exact ⟨absCode (codes cs) (other cs) c, by simp [hc, absPN]⟩
  · rintro ⟨hr, _⟩
    rw [Ne, absPN_unknown]; exact h5 hr
  · rintro ⟨hr, _⟩
    rw [Ne, absPN_unknown]; exact h6 hr

theorem absCode_mem (D : List Nat) (o c : Nat) : absCode D o c ∈ D ++ [o] := by
  unfold absCode
  split
  · exact List.mem_append_left _ (by assumption)
  · exact List.mem_append_right _ (List.mem_singleton.mpr rfl)

theorem absPN_mem (cs : List Country) (p : PN) : absPN (codes cs) (other cs) p ∈ pns cs := by
  cases p with
  | nat c => exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _
      (List.mem_map.mpr ⟨_, absCode_mem _ _ c, rfl⟩))
  | stateless => exact List.mem_cons_self
  | unknown => exact List.mem_cons_of_mem _ List.mem_cons_self

theorem and_mem_bools (b r : Bool) : (b && r) ∈ bools r := by
  cases r <;> cases b <;> simp [bools]

theorem abs_mem_dom (cs : List Country) (x : Case) (h : WF x) : absCase cs x ∈ dom cs := by
  unfold dom
  refine List.mem_flatMap.mpr ⟨_, absPN_mem cs x.m, List.mem_flatMap.mpr ⟨_, absPN_mem cs x.f, ?_⟩⟩
  unfold domSlice
  refine List.mem_filter.mpr ⟨?_, (wf_iff _).mpr (wf_abs cs x h)⟩
  refine List.mem_flatMap.mpr ⟨_, absCode_mem _ _ x.b, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, absCode_mem _ _ x.pm, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, absCode_mem _ _ x.pf, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, and_mem_bools x.married _, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, and_mem_bools x.paternity _, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, and_mem_bools x.mDesc _, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, and_mem_bools x.fDesc _, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, and_mem_bools x.mRes _, ?_⟩
  refine List.mem_flatMap.mpr ⟨_, and_mem_bools x.fRes _, ?_⟩
  exact List.mem_map.mpr ⟨_, and_mem_bools x.reg _, rfl⟩

/-! C2: the domain is exhaustive. -/
theorem c2 : C2 dom absCase := fun cs o x h =>
  ⟨abs_mem_dom cs x h, wf_abs cs x h, covered_abs cs o x⟩

/-! C3: the domain holds representatives only. -/

theorem absCode_fix {D : List Nat} {o c : Nat} (_ho : o ∉ D) (h : c ∈ D ++ [o]) : absCode D o c = c := by
  unfold absCode
  split
  · rfl
  · rename_i hc
    rcases List.mem_append.mp h with h | h
    · exact absurd h hc
    · exact (List.mem_singleton.mp h).symm

theorem absPN_fix {cs : List Country} {p : PN} (h : p ∈ pns cs) : absPN (codes cs) (other cs) p = p := by
  cases p with
  | nat c =>
    simp only [absPN, PN.nat.injEq]
    apply absCode_fix (other_not_mem cs)
    simp only [pns, List.mem_cons, reduceCtorEq, false_or, List.mem_map, PN.nat.injEq] at h
    obtain ⟨a, ha, rfl⟩ := h
    exact ha
  | stateless => rfl
  | unknown => rfl

theorem bools_fix {b r : Bool} (h : b ∈ bools r) : (b && r) = b := by
  cases r <;> cases b <;> simp_all [bools]

theorem c3 : C3 dom absCase := by
  intro cs x h
  unfold dom at h
  obtain ⟨m, hm, h⟩ := List.mem_flatMap.mp h
  obtain ⟨f, hf, h⟩ := List.mem_flatMap.mp h
  unfold domSlice at h
  have h := (List.mem_filter.mp h).1
  obtain ⟨b, hb, h⟩ := List.mem_flatMap.mp h
  obtain ⟨pm, hpm, h⟩ := List.mem_flatMap.mp h
  obtain ⟨pf, hpf, h⟩ := List.mem_flatMap.mp h
  obtain ⟨married, h1, h⟩ := List.mem_flatMap.mp h
  obtain ⟨paternity, h2, h⟩ := List.mem_flatMap.mp h
  obtain ⟨mDesc, h3, h⟩ := List.mem_flatMap.mp h
  obtain ⟨fDesc, h4, h⟩ := List.mem_flatMap.mp h
  obtain ⟨mRes, h5, h⟩ := List.mem_flatMap.mp h
  obtain ⟨fRes, h6, h⟩ := List.mem_flatMap.mp h
  obtain ⟨reg, h7, rfl⟩ := List.mem_map.mp h
  simp only [absCase, absPN_fix hm, absPN_fix hf, absCode_fix (other_not_mem cs) hb,
    absCode_fix (other_not_mem_with cs _) hpm, absCode_fix (other_not_mem_with cs _) hpf,
    bools_fix h1, bools_fix h2, bools_fix h3, bools_fix h4, bools_fix h5, bools_fix h6, bools_fix h7]

/-! C4: adding countries or rules can only shrink the uncovered set. -/

theorem plain_mono (cs cs' : List Country) (o : Opts) (x : Case) (hs : Sub cs cs') :
    Plain cs o x → Plain cs' o x := by
  rintro ⟨k, hk, r, hr, hc, hn, hh⟩
  obtain ⟨k', hk', he, hr'⟩ := hs k hk r hr
  exact ⟨k', hk', r, hr', hc, hn, by rw [he]; exact hh⟩

theorem c4 : C4 := by
  intro cs cs' o x hs hcov
  by_cases hp : Plain cs' o x
  · obtain ⟨k, hk, r, hr, hc, hn, hh⟩ := hp
    exact ⟨k, hk, r, hr, hc, (holds_os _ _ _ _ _ (fun h => hn (Or.inr h))).mp hh⟩
  · have hp0 : ¬ Plain cs o x := fun h => hp (plain_mono cs cs' o x hs h)
    obtain ⟨k, hk, r, hr, hc, hh⟩ := hcov
    obtain ⟨k', hk', he, hr'⟩ := hs k hk r hr
    refine ⟨k', hk', r, hr', hc, ?_⟩
    have e : (¬ Plain cs' o x) = (¬ Plain cs o x) := propext ⟨fun _ => hp0, fun _ => hp⟩
    rw [e, he]; exact hh

/-! C5 (headline) and C6. -/

theorem c5 : C5 absCase check := by
  intro cs o x hw
  rw [c1 cs o (absCase cs x)]
  obtain ⟨hd, hw', he⟩ := c2 cs o x hw
  constructor
  · intro hn; exact ⟨hd, hw', fun h => hn (he.mpr h)⟩
  · rintro ⟨_, _, hn⟩; exact fun h => hn (he.mp h)

theorem c6 : C6 absCase check := by
  intro cs cs' o x hs hw h
  rw [← c5 cs' o x hw] at h
  rw [← c5 cs o x hw]
  exact fun hc => h (c4 cs cs' o x hs hc)

/-! C7: the safeguards that close a case. -/

theorem sgAt_iff (o : Opts) (x : Case) (os : Bool) (k : Country) (j : Nat) :
    sgAt o x os k j = true ↔ ∃ r, k.rules[j]? = some r ∧ countsB o r = true ∧ isSgB r = true ∧
      evalB k.code x os r.cond = true := by
  unfold sgAt
  cases h : k.rules[j]? <;> simp [Bool.and_eq_true, and_assoc]

theorem c7 : C7 closers := by
  intro cs o x c j
  have e : ((!plainB cs o x) = true) = (¬ Plain cs o x) := by
    rw [← plain_iff]; simp
  unfold closers
  simp only [List.mem_flatMap, List.mem_map, List.mem_filter, List.mem_range, Prod.mk.injEq]
  constructor
  · rintro ⟨k, hk, j', ⟨_, hs⟩, rfl, rfl⟩
    obtain ⟨r, hr, hc, hg, he⟩ := (sgAt_iff _ _ _ _ _).mp hs
    refine ⟨k, hk, rfl, r, hr, (counts_iff o r).mp hc, (isSg_iff r).mp hg, ?_⟩
    rw [← e]; exact (eval_iff _ _ _ _).mp he
  · rintro ⟨k, hk, rfl, r, hr, hc, hg, hh⟩
    have hj : j < k.rules.length := by
      rcases Nat.lt_or_ge j k.rules.length with h | h
      · exact h
      · rw [List.getElem?_eq_none h] at hr; cases hr
    refine ⟨k, hk, j, ⟨hj, ?_⟩, rfl, rfl⟩
    rw [← e] at hh
    exact (sgAt_iff _ _ _ _ _).mpr ⟨r, hr, (counts_iff o r).mpr hc, (isSg_iff r).mpr hg,
      (eval_iff _ _ _ _).mpr hh⟩

/-! The runner evaluates the checker slice by slice; the slices make up the checker exactly. -/
theorem check_slices (cs : List Country) (o : Opts) :
    check cs o = (pns cs).flatMap fun m => (pns cs).flatMap fun f => checkSlice cs o m f := by
  unfold check dom checkSlice
  simp [List.filter_flatMap]

end Natl
