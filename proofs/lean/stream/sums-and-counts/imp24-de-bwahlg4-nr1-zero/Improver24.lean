-- proof-id: pf-79a8ab11b0f8
import WllLemmas.DivisorZero
import WllLemmas.Quotients
/-!
IMPROVER #24 (19 Dec 2026). Lead rdlnp-2: Germany, Bundeswahlgesetz (2023 text, BVerfG 2 BvF 1/23 footnote),
Oberverteilung of the seats left after successful independents. Official text: gesetze-im-internet.de/bwahlg
§§ 1, 4, 5, 6 (re-read 19 Dec 2026).

The lead's model (RDLN-P/out/DE.lean) let an Oberverteilung be any award that uses up the seats and gives
seats only to considered parties, and set § 4(2) S.2 Nr.1 aside ("only reduces the counted votes"). Its
`base` theorem (a considered first party always has an Oberverteilung) is a fact about that relaxation, not
the law: § 5 divides the counted Zweitstimmen by a divisor, and Nr.1 can make the counted Zweitstimmen of
EVERY considered party zero. Here an Oberverteilung must follow § 5 (divisor P/Q, rounding to the nearest
whole number, a half either way) on the counted votes `c`, while the 5 % bar keeps all valid Zweitstimmen `z`.
-/
open WllLemmas.DivisorZero

namespace Improver24

/-- `z`: Zweitstimmen for the party's Landeslisten (§ 4(2) S.1; its share for the 5 % bar, Nr.2 «der im
Wahlgebiet abgegebenen gültigen Zweitstimmen»). `c`: those still counted after § 4(2) S.2 Nr.1 «Nicht
berücksichtigt werden dabei 1. die Zweitstimmen derjenigen Wähler, die ihre Erststimme für einen Bewerber
abgegeben haben, der gemäß § 6 Absatz 2 erfolgreich ist» (c ≤ z). `w`: Wahlkreise its candidates won.
`minority`: § 4(2) S.3 list of a party of a national minority. -/
structure Party where
  z : Nat
  c : Nat
  w : Nat
  minority : Bool

structure Poll where
  parties : List Party
  indep : Nat
  districts : indep + (parties.map Party.w).sum = 299

def Poll.Z (p : Poll) : Nat := (p.parties.map Party.z).sum

/-- Nr.2 with S.3 and the BVerfG footnote: considered iff minority list, or at least 5 % of all valid
Zweitstimmen, or candidates won at least three Wahlkreise. -/
def considered (p : Poll) (q : Party) : Prop :=
  q.minority = true ∨ 5 * p.Z ≤ 100 * q.z ∨ 3 ≤ q.w

/-- § 1(1) 630 seats; § 4(1) S.2 minus the successful independents (§ 6(2)). -/
def Poll.available (p : Poll) : Nat := 630 - p.indep

/-- § 4(2) «im Verhältnis der Zahl der Zweitstimmen ... nach § 5 verteilt»; § 5(1) «die Zahl der zu
berücksichtigenden Zweitstimmen ... durch den ... Zuteilungsdivisor geteilt und ... gerundet»; § 5(2) the
divisor «so bestimmt, dass alle verfügbaren Sitze verteilt werden»; § 5(3) rounding, a half either way
(lot among the possible awards). Any divisor P/Q > 0 is allowed. -/
def lawful (p : Poll) (ps : List (Party × Nat)) : Prop :=
  ps.map Prod.fst = p.parties ∧ (ps.map Prod.snd).sum = p.available ∧
  ∃ P Q : Nat, 0 < P ∧ 0 < Q ∧ ∀ e ∈ ps,
    (considered p e.1 → websterOk P Q e.1.c e.2) ∧ (¬ considered p e.1 → e.2 = 0)

theorem available_pos (p : Poll) : 0 < p.available := by
  have := p.districts
  unfold Poll.available
  omega

/-- General theorem, every poll: if every considered party has zero counted Zweitstimmen, no lawful
Oberverteilung exists (the lead's face, no considered party, is the vacuous case). -/
theorem no_lawful (p : Poll) (h : ∀ q ∈ p.parties, considered p q → q.c = 0) :
    ¬ ∃ ps, lawful p ps := by
  rintro ⟨ps, hmap, hsum, P, Q, hP, _hQ, hall⟩
  have hz : ∀ e ∈ ps, e.2 = 0 := by
    intro e he
    by_cases hc : considered p e.1
    · have hmem : e.1 ∈ p.parties := by
        rw [← hmap]; exact List.mem_map.2 ⟨e, he, rfl⟩
      have hw := (hall e he).1 hc
      rw [h e.1 hmem hc] at hw
      exact webster_zero hP hw
    · exact (hall e he).2 hc
  have h0 := sum_snd_zero ps hz
  have hpos := available_pos p
  omega

/-- Necessary condition, every poll: a lawful Oberverteilung needs a considered party with counted votes. -/
theorem needs_counted (p : Poll) (h : ∃ ps, lawful p ps) : ∃ q ∈ p.parties, considered p q ∧ 0 < q.c := by
  apply Classical.byContradiction
  intro hn
  apply no_lawful p _ h
  intro q hq hc
  apply Classical.byContradiction
  intro h0
  exact hn ⟨q, hq, hc, by omega⟩

/-- Sufficiency when one party carries all counted votes of considered parties: it takes every seat. -/
theorem exists_single (p : Poll) (q : Party) (rest : List Party) (hq : p.parties = q :: rest)
    (hcons : considered p q) (hpos : 0 < q.c) (hrest : ∀ r ∈ rest, considered p r → r.c = 0) :
    ∃ ps, lawful p ps := by
  refine ⟨(q, p.available) :: rest.map (fun r => (r, 0)), ?_, ?_, q.c, p.available, hpos,
    available_pos p, ?_⟩
  · simp [hq, List.map_map, Function.comp_def]
  · have : ((rest.map (fun r => (r, 0))).map Prod.snd).sum = 0 :=
      sum_snd_zero _ (by intro e he; simp at he; obtain ⟨r, _, rfl⟩ := he; rfl)
    simp only [List.map_cons, List.sum_cons]
    omega
  · intro e he
    rcases List.mem_cons.1 he with rfl | he'
    · exact ⟨fun _ => webster_full q.c p.available, fun hn => absurd hcons hn⟩
    · simp at he'
      obtain ⟨r, hr, rfl⟩ := he'
      exact ⟨fun hc => by rw [hrest r hr hc]; exact webster_zero_zero _ _, fun _ => rfl⟩

/-- Exact, for polls where at most the first party has counted votes among considered parties. -/
theorem single_iff (p : Poll) (q : Party) (rest : List Party) (hq : p.parties = q :: rest)
    (hrest : ∀ r ∈ rest, considered p r → r.c = 0) :
    (∃ ps, lawful p ps) ↔ (considered p q ∧ 0 < q.c) := by
  constructor
  · intro h
    obtain ⟨r, hr, hc, hpos⟩ := needs_counted p h
    rw [hq] at hr
    rcases List.mem_cons.1 hr with rfl | hr'
    · exact ⟨hc, hpos⟩
    · have := hrest r hr' hc; omega
  · rintro ⟨hc, hpos⟩
    exact exists_single p q rest hq hc hpos hrest

/-- Exact, every poll, any number of parties: a lawful Oberverteilung exists iff some considered party has a counted
Zweitstimme. -/
theorem lawful_iff (p : Poll) : (∃ ps, lawful p ps) ↔ ∃ q ∈ p.parties, considered p q ∧ 0 < q.c := by
  refine ⟨needs_counted p, fun ⟨q, hq, hc, hpos⟩ => ?_⟩
  classical
  obtain ⟨ps, hmap, hsum, P, Q, hP, hQ, hall⟩ :=
    (WllLemmas.Quotients.webster_iff (fun q => if considered p q then q.c else 0) p.parties p.available
      (available_pos p)).2 ⟨q, hq, by simpa [hc] using hpos⟩
  refine ⟨ps, hmap, hsum, P, Q, hP, hQ, fun e he => ⟨fun h => ?_, fun h => ?_⟩⟩
  · have := hall e he
    rwa [if_pos h] at this
  · have := hall e he
    rw [if_neg h] at this
    exact webster_zero hP this

/-! Minimal pairs. -/

/-- P1: every voter in all 299 Wahlkreise votes for the local independent and gives the Zweitstimme to
party A: A has 100 % of the valid Zweitstimmen, Nr.1 leaves it none counted. -/
def P1 : Poll := ⟨[⟨299000, 0, 0, false⟩], 299, rfl⟩
/-- P2: the same, but one A voter's Erststimme went to a losing candidate (one counted Zweitstimme). -/
def P2 : Poll := ⟨[⟨299000, 1, 0, false⟩], 299, rfl⟩
/-- Mutation M1: Nr.1 dropped (every Zweitstimme counted). -/
def M1 : Poll := ⟨[⟨299000, 299000, 0, false⟩], 299, rfl⟩
/-- P4: B is considered only through three Wahlkreise (1 Zweitstimme, not counted); 21 parties with
100 counted Zweitstimmen each stay below 5 % (100 of 2101) and win no Wahlkreis; 296 independents. -/
def P4 : Poll := ⟨⟨1, 0, 3, false⟩ :: List.replicate 21 ⟨100, 100, 0, false⟩, 296, by decide⟩

example : P1.available = 331 := rfl
theorem P1_considered : considered P1 ⟨299000, 0, 0, false⟩ := Or.inr (Or.inl (by decide))
theorem P1_none : ¬ ∃ ps, lawful P1 ps :=
  no_lawful P1 (by intro q hq _; simp [P1] at hq; rw [hq])
/-- The lead's `base` fails for the law: the first party is considered, yet no Oberverteilung. -/
theorem base_fails : ∃ p : Poll, ∃ q rest, p.parties = q :: rest ∧ considered p q ∧ ¬ ∃ ps, lawful p ps :=
  ⟨P1, _, [], rfl, P1_considered, P1_none⟩
theorem P2_some : ∃ ps, lawful P2 ps :=
  exists_single P2 _ [] rfl (Or.inr (Or.inl (by decide))) (by decide) (by simp)
theorem M1_some : ∃ ps, lawful M1 ps :=
  exists_single M1 _ [] rfl (Or.inr (Or.inl (by decide))) (by decide) (by simp)
example : P4.available = 334 := rfl
theorem P4_none : ¬ ∃ ps, lawful P4 ps := by
  apply no_lawful
  intro q hq hc
  simp [P4] at hq
  rcases hq with rfl | rfl
  · rfl
  · exfalso
    unfold considered Poll.Z P4 at hc
    simp at hc

end Improver24
#print axioms Improver24.no_lawful
#print axioms Improver24.needs_counted
#print axioms Improver24.single_iff
#print axioms Improver24.lawful_iff
#print axioms Improver24.base_fails
#print axioms Improver24.P2_some
#print axioms Improver24.P4_none
