-- proof-id: pf-f37372459df4
import WllLemmas.AwardExact
/-!
RDLN-P lead 2 (19 Dec 2026). Germany, Bundeswahlgesetz as amended 2023: upper distribution of Bundestag
seats. Held keys p:00f7xdp80 (§4), p:00f7xe316 (§5), p:00f7xcn49 (§1), p:00f7xea17 (§6), p:00f7xd1d2 (§20).
Publisher: https://www.gesetze-im-internet.de/bwahlg/ (checked 19 Dec 2026: same wording; §4 footnote applies
BVerfG 30 July 2024, 2 BvF 1/23: parties under 5 % are left out only if their candidates won fewer than
three Wahlkreise).

-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact

namespace RDLNP.DE

/-- A party standing with Landeslisten.
`z`: its Zweitstimmen (§4(2) «Zahl der Zweitstimmen, die im Wahlgebiet für die Landeslisten der Partei
abgegeben wurden»); `w`: Wahlkreise where its Wahlkreisbewerber got «die meisten Erststimmen» (§6(1) S.1);
`minority`: §4(2) S.3 «Listen, die von Parteien nationaler Minderheiten eingereicht wurden». -/
structure Party where
  z : Nat
  w : Nat
  minority : Bool

/-- §1(3) «in 299 Wahlkreisen»: each Wahlkreis has one winner, a party candidate or an independent
(§6(2) «Ein Bewerber, der nach § 20 Absatz 3 vorgeschlagen ist, ist ... gewählt, wenn er die meisten
Erststimmen auf sich vereinigt»). `indep` = independents so elected. -/
structure Poll where
  parties : List Party
  indep : Nat
  districts : indep + (parties.map Party.w).sum = 299

/-- §4(2) S.2 Nr.2 «der im Wahlgebiet abgegebenen gültigen Zweitstimmen»: all valid Zweitstimmen are cast
for party Landeslisten. -/
def Poll.Z (p : Poll) : Nat := (p.parties.map Party.z).sum

/-- §4(2) S.2 «Nicht berücksichtigt werden dabei ... 2. Parteien, die weniger als 5 Prozent der im
Wahlgebiet abgegebenen gültigen Zweitstimmen erhalten haben.» S.3 «Satz 2 Nummer 2 findet keine
Anwendung auf Listen, die von Parteien nationaler Minderheiten eingereicht wurden.» Footnote (BVerfG,
2 BvF 1/23): left out «nur dann ..., wenn ihre Bewerber in weniger als drei Wahlkreisen» won.
A party is considered iff minority list, or at least 5 %, or at least three Wahlkreise. -/
def considered (p : Poll) (q : Party) : Prop :=
  q.minority = true ∨ passes 5 100 p.Z q.z ∨ 3 ≤ q.w

/-- §4(1) S.2 «Von der Gesamtzahl der Sitze wird die Zahl der nach § 6 Absatz 2 erfolgreichen
Wahlkreisbewerber abgezogen.»  §1(1) «Der Deutsche Bundestag besteht aus 630 Abgeordneten.» -/
def Poll.available (p : Poll) : Nat := 630 - p.indep

/-- §4(1) «wird ... zunächst auf die Parteien ... verteilt»; §4(2) «Zwischen den Parteien werden die Sitze
im Verhältnis der Zahl der Zweitstimmen ... nach § 5 verteilt (Oberverteilung)»; §5(2) «Der
Zuteilungsdivisor wird so bestimmt, dass alle verfügbaren Sitze verteilt werden.» Whatever divisor,
rounding (§5(3)), lot or majority clause (§4(4), which needs a party «zu berücksichtigenden»), an
Oberverteilung pairs each party with a seat count, uses up the available seats, and gives seats only to
considered parties. -/
def Oberverteilung (p : Poll) (ps : List (Party × Nat)) : Prop :=
  ps.map Prod.fst = p.parties ∧ Award (considered p) ps p.available

theorem available_pos (p : Poll) : 0 < p.available := by
  have := p.districts
  unfold Poll.available
  omega

/-- General theorem, every poll: if no party is considered, no Oberverteilung exists. -/
theorem no_distribution (p : Poll) (none : ∀ q ∈ p.parties, ¬ considered p q) :
    ¬ ∃ ps, Oberverteilung p ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (considered p) ps p.available (available_pos p) ?_ haw
  intro e he
  apply none
  rw [← hmap]
  exact List.mem_map.2 ⟨e, he, rfl⟩

/-- Reachability of the 5 % part, sharp: n ≥ 1 parties sharing positive Zweitstimmen can all fall
below 5 % iff n ≥ 21. -/
theorem all_below_exact (n : Nat) :
    (∃ zs : List Nat, zs.length = n ∧ 0 < zs.sum ∧ ∀ z ∈ zs, ¬ passes 5 100 zs.sum z) ↔ 21 ≤ n := by
  rw [allFail_iff 5 100 n]
  omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ zs : List Nat, zs.length = n ∧ 0 < zs.sum ∧ ∀ z ∈ zs, ¬ passes 5 100 zs.sum z) ↔ 21 ≤ n := all_below_exact n

theorem sumw_zero : ∀ n c : Nat, ((List.replicate n (Party.mk c 0 false)).map Party.w).sum = 0
  | 0, _ => rfl
  | n + 1, c => by simp only [List.replicate_succ, List.map_cons, List.sum_cons]; rw [sumw_zero n c]

theorem sumz : ∀ n c : Nat, ((List.replicate n (Party.mk c 0 false)).map Party.z).sum = n * c
  | 0, _ => by simp
  | n + 1, c => by
    simp only [List.replicate_succ, List.map_cons, List.sum_cons]
    rw [sumz n c, Nat.succ_mul, Nat.add_comm]

/-- The poll: n non-minority parties with c Zweitstimmen each; independents win all 299 Wahlkreise. -/
def equalPoll (n c : Nat) : Poll :=
  ⟨List.replicate n (Party.mk c 0 false), 299, by rw [sumw_zero]⟩

theorem equal_none (n c : Nat) (hn : 21 ≤ n) (hc : 0 < c) :
    ∀ q ∈ (equalPoll n c).parties, ¬ considered (equalPoll n c) q := by
  intro q hq
  simp only [equalPoll] at hq
  rw [List.eq_of_mem_replicate hq]
  intro h
  rcases h with h | h | h
  · exact Bool.noConfusion h
  · have hZ : (equalPoll n c).Z = n * c := sumz n c
    unfold passes at h
    rw [hZ] at h
    have : 21 * c ≤ n * c := Nat.mul_le_mul_right c hn
    simp only at h
    omega
  · simp at h

/-- Main result: for every n ≥ 21 and c > 0 the poll above (331 available seats) admits no
Oberverteilung satisfying §§4-5. -/
theorem cannot_distribute (n c : Nat) (hn : 21 ≤ n) (hc : 0 < c) :
    ¬ ∃ ps, Oberverteilung (equalPoll n c) ps :=
  no_distribution _ (equal_none n c hn hc)

/-- Base case (before the conflict): if the first party is considered, an Oberverteilung exists. -/
theorem base (p : Poll) (q : Party) (rest : List Party) (hq : p.parties = q :: rest)
    (h : considered p q) : ∃ ps, Oberverteilung p ps :=
  ⟨(q, p.available) :: rest.map (fun w => (w, 0)),
   by simp only [List.map_cons]; rw [fst_pad, hq],
   award_of_pass (considered p) q rest p.available h⟩

example : (equalPoll 21 100000).available = 331 := rfl
example : ¬ ∃ ps, Oberverteilung (equalPoll 21 100000) ps := cannot_distribute 21 100000 (by decide) (by decide)
/-- Base instance: one party with 5 of 25 Zweitstimmen-units next to 20 equal parties: it is considered. -/
example : ∃ ps, Oberverteilung ⟨Party.mk 5 0 false :: List.replicate 20 (Party.mk 1 0 false), 299,
    by decide⟩ ps :=
  base _ _ _ rfl (Or.inr (Or.inl (by unfold passes Poll.Z; decide)))

/-- Exact, every poll: an Oberverteilung exists iff some party is considered. -/
theorem oberverteilung_iff (p : Poll) : (∃ ps, Oberverteilung p ps) ↔ ∃ q ∈ p.parties, considered p q :=
  (award_map_iff (considered p) p.parties p.available).trans (or_iff_right (Nat.ne_of_gt (available_pos p)))

/-- Exact on the equal polls above: possible iff n ≤ 20. The planted fault is the poll one party short of the
threshold: the seats can be distributed. -/
theorem equal_iff (n c : Nat) (hn : 0 < n) (hc : 0 < c) :
    (∃ ps, Oberverteilung (equalPoll n c) ps) ↔ n ≤ 20 := by
  rw [oberverteilung_iff]
  constructor
  · rintro ⟨q, hq, h⟩
    exact Nat.le_of_not_lt fun hlt => equal_none n c hlt hc q hq h
  · intro h
    refine ⟨⟨c, 0, false⟩, List.mem_replicate.2 ⟨by omega, rfl⟩, Or.inr (Or.inl ?_)⟩
    rw [show (equalPoll n c).Z = n * c from sumz n c]
    exact (equal_passes_iff 5 100 n c hc).2 (by omega)

end RDLNP.DE
#print axioms RDLNP.DE.no_distribution
#print axioms RDLNP.DE.all_below_iff
#print axioms RDLNP.DE.cannot_distribute
#print axioms RDLNP.DE.base
#print axioms RDLNP.DE.oberverteilung_iff
#print axioms RDLNP.DE.equal_iff
