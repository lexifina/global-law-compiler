-- proof-id: pf-352ee328e5ee
import WllLemmas.PooledGate
import WllLemmas.Quotients
/-!
IMPROVER #25 (19 Dec 2026). Lead rdlnp-1: Spain, LOREG (LO 5/1985) art 163.1(a)-(c) with art 162,
Congress seats of a provincial circunscripción. Official text: https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672
(BOE open-data API, 19 Dec 2026: art 163 one version, in force since 21 Jun 1985; art 96.5 «Se considera
voto en blanco, pero válido, el sobre que no contenga papeleta»).
`Poll`, `remains`, `Attribution` are copied verbatim from the lead.
Added: exact iff for every poll (attribution exists iff some candidatura reaches 3 %), exact reachability
with blank ballots (the blank route and the 34-list route are one condition), boundary pairs at
«al menos, el 3 por 100», and a faithful cuadro model of 163.1(b)-(c) (cells, decreasing quotients).
-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.PooledGate

namespace Improver25

structure Poll where
  votes : List Nat
  blank : Nat
  seats : Nat
  province : 2 ≤ seats

/-- 163.1(a) «los votos válidos emitidos en la circunscripción»: candidatura votes plus blank votes (96.5). -/
def Poll.valid (p : Poll) : Nat := p.votes.sum + p.blank

/-- 163.1(a)-(b): a candidatura remains iff its votes are at least 3/100 of the valid votes. -/
def remains (p : Poll) (v : Nat) : Prop := passes 3 100 p.valid v

/-- The lead's relaxed attribution: any seat counts using up S, positive only for remaining candidaturas. -/
def Attribution (p : Poll) (ps : List (Nat × Nat)) : Prop :=
  ps.map Prod.fst = p.votes ∧ Award (remains p) ps p.seats

theorem no_attribution (p : Poll) (low : ∀ v ∈ p.votes, ¬ remains p v) :
    ¬ ∃ ps, Attribution p ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (remains p) ps p.seats (by have := p.province; omega) ?_ haw
  intro e he
  apply low
  rw [← hmap]
  exact List.mem_map.2 ⟨e, he, rfl⟩

theorem pad_snd_sum (l : List Nat) : ((l.map (fun w => (w, 0))).map Prod.snd).sum = 0 :=
  seats_zero _ (by
    intro e he
    obtain ⟨w, _, rfl⟩ := List.mem_map.1 he
    rfl)

/-- 1. Exact, every poll (any lists, votes, blank ballots, S ≥ 2): an attribution exists iff some
candidatura reaches 3 % of the valid votes. Generalises the lead's `base` (first candidatura only). -/
theorem exact_iff (p : Poll) : (∃ ps, Attribution p ps) ↔ ∃ v ∈ p.votes, remains p v := by
  constructor
  · rintro ⟨ps, hps⟩
    exact Classical.byContradiction fun hne =>
      no_attribution p (fun v hv hr => hne ⟨v, hv, hr⟩) ⟨ps, hps⟩
  · rintro ⟨v, hv, hr⟩
    obtain ⟨s, t, hst⟩ := List.append_of_mem hv
    refine ⟨s.map (fun w => (w, 0)) ++ (v, p.seats) :: t.map (fun w => (w, 0)), ?_, ?_, ?_⟩
    · simp only [List.map_append, List.map_cons, fst_pad]
      exact hst.symm
    · rw [List.map_append, List.sum_append, List.map_cons, List.sum_cons, pad_snd_sum, pad_snd_sum]
      omega
    · intro e he hpos
      rcases List.mem_append.1 he with h1 | h2
      · obtain ⟨w, _, rfl⟩ := List.mem_map.1 h1
        exact absurd hpos (Nat.lt_irrefl 0)
      · rcases List.mem_cons.1 h2 with rfl | h3
        · exact hr
        · obtain ⟨w, _, rfl⟩ := List.mem_map.1 h3
          exact absurd hpos (Nat.lt_irrefl 0)

/-- 2. Exact reachability with blank ballots: n candidaturas sharing L votes, with B blank ballots, can
all fall below 3 % iff L ≤ n · ⌊(3(L+B) − 1)/100⌋. -/
theorem reach_iff (n L B : Nat) (hV : 0 < L + B) :
    (∃ vs : List Nat, vs.length = n ∧ vs.sum = L ∧ ∀ v ∈ vs, ¬ passes 3 100 (L + B) v)
      ↔ L ≤ n * ((3 * (L + B) - 1) / 100) :=
  pooled_iff 3 100 n L B (by decide) (by omega)

/-- 3. Equal candidaturas with blank ballots, exact: n ≥ 1 lists of c votes and B blank ballots leave the
seats with no recipient iff 100c < 3(nc + B). n = 1: the blank route (97c < 3B, blanks over 97 %);
n = 33: c < 3B; n ≥ 34: always (c > 0). -/
theorem equal_blank_iff (n c B S : Nat) (hS : 2 ≤ S) (hn : 0 < n) :
    (¬ ∃ ps, Attribution ⟨List.replicate n c, B, S, hS⟩ ps) ↔ c * 100 < 3 * (n * c + B) := by
  rw [exact_iff]
  have hmem : ∀ v, v ∈ List.replicate n c ↔ v = c := fun v => by
    simp [List.mem_replicate]; omega
  constructor
  · intro h
    apply Nat.lt_of_not_le
    intro hle
    apply h
    refine ⟨c, (hmem c).2 rfl, ?_⟩
    simp only [remains, Poll.valid, passes]
    rw [sum_rep]
    exact hle
  · rintro hlt ⟨v, hv, hr⟩
    rw [(hmem v).1 hv] at hr
    simp only [remains, Poll.valid, passes] at hr
    rw [sum_rep] at hr
    omega

theorem blank_route (c B S : Nat) (hS : 2 ≤ S) :
    (¬ ∃ ps, Attribution ⟨[c], B, S, hS⟩ ps) ↔ 97 * c < 3 * B := by
  have := equal_blank_iff 1 c B S hS (by decide)
  simp only [List.replicate] at this
  rw [this]
  omega

/-- Boundary pair at «al menos, el 3 por 100» (33 lists of 3 votes): one blank ballot, valid 100, each
list exactly 3 %: an attribution exists; two blank ballots, valid 101: none. -/
example : ∃ ps, Attribution ⟨List.replicate 33 3, 1, 2, by decide⟩ ps :=
  (exact_iff _).2 ⟨3, by simp,
    by simp only [remains, Poll.valid, passes]; decide⟩
example : ¬ ∃ ps, Attribution ⟨List.replicate 33 3, 2, 2, by decide⟩ ps :=
  no_attribution _ (by
    intro v hv
    rw [List.eq_of_mem_replicate hv]
    simp only [remains, Poll.valid, passes]
    decide)
/- Null votes are not valid votes (96.1-4) and do not enter the base: 33 lists of 3, 1 blank and any
number of null ballots is the first poll above (the model has no null field by design). -/
/-- Blank route instance: one list of 3 votes and 98 blank ballots (3 % of 101 > 3): no attribution;
97 blank ballots (exactly 3 %): an attribution. -/
example : ¬ ∃ ps, Attribution ⟨[3], 98, 2, by decide⟩ ps := (blank_route 3 98 2 _).2 (by decide)
example : ∃ ps, Attribution ⟨[3], 97, 2, by decide⟩ ps :=
  Classical.byContradiction fun h => absurd ((blank_route 3 97 2 _).1 h) (by decide)

/-! ### 4. Faithful cuadro of 163.1(b)-(c) -/

/-- A cell of the cuadro: (index of a remaining candidatura, divisor d with 1 ≤ d ≤ S).
163.1(c) «Se divide ... por 1, 2, 3, etcétera, hasta un número igual al de escaños». -/
def InCuadro (p : Poll) (c : Nat × Nat) : Prop :=
  ∃ h : c.1 < p.votes.length, remains p (p.votes[c.1]) ∧ 1 ≤ c.2 ∧ c.2 ≤ p.seats

/-- quotient of cell a ≤ quotient of cell b (votes/d, cross-multiplied). -/
def qle (p : Poll) (a b : Nat × Nat) : Prop := p.votes.getD a.1 0 * b.2 ≤ p.votes.getD b.1 0 * a.2

/-- «Los escaños se atribuyen a las candidaturas que obtengan los cocientes mayores en el cuadro,
atendiendo a un orden decreciente»: S distinct cells of the cuadro, none below a cell left out
(163.1(d) ties: any order allowed). -/
def TableAttribution (p : Poll) (cs : List (Nat × Nat)) : Prop :=
  cs.length = p.seats ∧ cs.Nodup ∧ (∀ c ∈ cs, InCuadro p c) ∧
    ∀ c ∈ cs, ∀ c', InCuadro p c' → c' ∉ cs → qle p c' c

/-- The error in the faithful model: no candidatura at 3 % ⇒ empty cuadro ⇒ no seat attributed. -/
theorem no_table (p : Poll) (low : ∀ v ∈ p.votes, ¬ remains p v) : ¬ ∃ cs, TableAttribution p cs := by
  rintro ⟨cs, hl, _, hin, _⟩
  cases cs with
  | nil =>
    have := p.province
    simp only [List.length_nil] at hl
    omega
  | cons c rest =>
    obtain ⟨h, hr, _⟩ := hin c (List.mem_cons_self ..)
    exact low _ (List.getElem_mem h) hr

/-- Faithful base: exactly one candidatura remains ⇒ the cuadro is its S cells, all taken. -/
theorem single_table (p : Poll) (i0 : Nat) (h0 : i0 < p.votes.length) (r0 : remains p (p.votes[i0]))
    (only : ∀ j (hj : j < p.votes.length), remains p (p.votes[j]) → j = i0) :
    ∃ cs, TableAttribution p cs := by
  refine ⟨(List.range p.seats).map (fun d => (i0, d + 1)), by simp, ?_, ?_, ?_⟩
  · exact List.Pairwise.map _ (fun a b hab h => hab (by simpa using h)) (List.nodup_range ..)
  · intro c hc
    obtain ⟨d, hd, rfl⟩ := List.mem_map.1 hc
    have hd' := List.mem_range.1 hd
    exact ⟨h0, r0, by omega, by omega⟩
  · intro c _ c' hc' hn
    exfalso
    apply hn
    obtain ⟨a, b⟩ := c'
    obtain ⟨h', r', d1, d2⟩ := hc'
    have ha : a = i0 := only a h' r'
    apply List.mem_map.2
    refine ⟨b - 1, List.mem_range.2 (by simp only at d1 d2; omega), ?_⟩
    simp only at d1
    rw [ha]
    congr 1
    omega

/-- Exact, every poll: the seats can be given to the largest quotients of the cuadro iff some candidatura reaches 3 %.
Several remaining candidaturas and ties included. -/
theorem table_iff (p : Poll) : (∃ cs, TableAttribution p cs) ↔ ∃ v ∈ p.votes, remains p v := by
  constructor
  · intro h
    exact Classical.byContradiction fun hne => no_table p (fun v hv hr => hne ⟨v, hv, hr⟩) h
  · rintro ⟨v, hv, hr⟩
    classical
    obtain ⟨i0, h0, rfl⟩ := List.getElem_of_mem hv
    let L := ((List.range p.votes.length).flatMap fun i => (List.range p.seats).map fun d => (i, d + 1)).filter
      fun c => decide (InCuadro p c)
    have mem : ∀ c, c ∈ L ↔ InCuadro p c := by
      intro ⟨i, d⟩
      simp only [L, List.mem_filter, decide_eq_true_eq]
      refine ⟨fun h => h.2, fun h => ⟨?_, h⟩⟩
      obtain ⟨hi, _, h1, h2⟩ := h
      simp only at hi h1 h2
      refine List.mem_flatMap.2 ⟨i, List.mem_range.2 hi, List.mem_map.2 ⟨d - 1, List.mem_range.2 (by omega), ?_⟩⟩
      congr 1; omega
    obtain ⟨cs, hl, hnd, hin, htop⟩ := WllLemmas.Quotients.top_exists (qle p) p.seats L
      ((List.range p.seats).map fun d => (i0, d + 1)) (fun _ _ _ _ => Nat.le_total ..)
      (fun a _ b hb c _ h1 h2 => WllLemmas.Quotients.ratio_trans (by obtain ⟨_, _, h, _⟩ := (mem b).1 hb; exact h) h1 h2)
      (List.Pairwise.map _ (fun a b hab h => hab (by simpa using h)) (List.nodup_range ..))
      (fun c hc => by
        obtain ⟨d, hd, rfl⟩ := List.mem_map.1 hc
        have hd' := List.mem_range.1 hd
        exact (mem _).2 ⟨h0, hr, by simp only; omega, by simp only; omega⟩)
      (by simp)
    exact ⟨cs, hl, hnd, fun c hc => (mem c).1 (hin c hc), fun c hc c' hc' hn => htop c hc c' ((mem c').2 hc') hn⟩

/-- Lead's face in the faithful model: 34 equal lists, no blank ballots, any S ≥ 2. -/
theorem cannot_fill_table (S n c : Nat) (hS : 2 ≤ S) (hn : 34 ≤ n) (hc : 0 < c) :
    ¬ ∃ cs, TableAttribution ⟨List.replicate n c, 0, S, hS⟩ cs :=
  no_table _ (by
    intro v hv
    rw [List.eq_of_mem_replicate hv]
    simp only [remains, Poll.valid, passes]
    rw [sum_rep]
    have : 34 * c ≤ n * c := Nat.mul_le_mul_right c hn
    omega)

end Improver25
#print axioms Improver25.exact_iff
#print axioms Improver25.reach_iff
#print axioms Improver25.equal_blank_iff
#print axioms Improver25.blank_route
#print axioms Improver25.no_table
#print axioms Improver25.single_table
#print axioms Improver25.table_iff
#print axioms Improver25.cannot_fill_table
