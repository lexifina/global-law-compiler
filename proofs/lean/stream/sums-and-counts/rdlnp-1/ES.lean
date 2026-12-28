-- proof-id: pf-9fc9853556d9
import WllLemmas.AwardExact
/-!
RDLN-P lead 1 (19 Dec 2026). Spain, Ley Orgánica 5/1985 (LOREG), arts 162-163: Congress seats of a
provincial circunscripción. Held keys p:00hn6z190 (art 163), p:00hn6yw00 (art 162), p:00hn6yxb5 (art 169).
Publisher: https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672 (consolidated 02/07/2026; arts 162-164).

-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact

namespace RDLNP.ES

/-- One provincial circunscripción.
162.1 «El Congreso está formado por trescientos cincuenta Diputados.»
162.2 «A cada provincia le corresponde un mínimo inicial de dos Diputados.»
162.4 «El Decreto de convocatoria debe especificar el número de Diputados a elegir en cada circunscripción»
163.2 (Ceuta, Melilla: «será proclamado electo el candidato que mayor número de votos») is outside this model.
`blank`: blank ballots, which count among valid votes; any number, including none. -/
structure Poll where
  votes : List Nat
  blank : Nat
  seats : Nat
  province : 2 ≤ seats

/-- 163.1(a) «los votos válidos emitidos en la circunscripción»: votes for candidaturas plus blank votes. -/
def Poll.valid (p : Poll) : Nat := p.votes.sum + p.blank

/-- 163.1(a) «No se tienen en cuenta aquellas candidaturas que no hubieran obtenido, al menos, el 3 por 100
de los votos válidos emitidos en la circunscripción.»  163.1(b) «las restantes candidaturas»:
a candidatura stays in the table iff its votes are at least 3/100 of the valid votes. -/
def remains (p : Poll) (v : Nat) : Prop := passes 3 100 p.valid v

/-- 163.1 «La atribución de los escaños en función de los resultados del escrutinio se realiza conforme a
las siguientes reglas»; (c) «Los escaños se atribuyen a las candidaturas que obtengan los cocientes mayores
en el cuadro»; (d) ties by total votes, then lot. Whatever the quotient table, ties or lot, an attribution
pairs each candidatura (its votes) with a seat count, uses up the circunscripción's seats, and gives seats
only to candidaturas that remain under (a)/(b). -/
def Attribution (p : Poll) (ps : List (Nat × Nat)) : Prop :=
  ps.map Prod.fst = p.votes ∧ Award (remains p) ps p.seats

/-- General theorem, every poll (any number of lists, any votes, any blank votes, any S ≥ 2):
if every candidatura is below 3 %, no attribution of the circunscripción's seats exists. -/
theorem no_attribution (p : Poll) (low : ∀ v ∈ p.votes, ¬ remains p v) :
    ¬ ∃ ps, Attribution p ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (remains p) ps p.seats (by have := p.province; omega) ?_ haw
  intro e he
  apply low
  rw [← hmap]
  exact List.mem_map.2 ⟨e, he, rfl⟩

/-- Reachability, sharp: with no blank votes, n ≥ 1 candidaturas can all fall below 3 % iff n ≥ 34. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 3 100 vs.sum v) ↔ 34 ≤ n := by
  rw [allFail_iff 3 100 n]
  omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 3 100 vs.sum v) ↔ 34 ≤ n := all_below_exact n

/-- The equal poll: n candidaturas with c votes each, no blank votes, S seats. -/
def equalPoll (S n c : Nat) (hS : 2 ≤ S) : Poll := ⟨List.replicate n c, 0, S, hS⟩

theorem equal_low (S n c : Nat) (hS : 2 ≤ S) (hn : 34 ≤ n) (hc : 0 < c) :
    ∀ v ∈ (equalPoll S n c hS).votes, ¬ remains (equalPoll S n c hS) v := by
  intro v hv
  simp only [equalPoll] at hv
  rw [List.eq_of_mem_replicate hv]
  show ¬ 3 * ((List.replicate n c).sum + 0) ≤ c * 100
  rw [sum_rep]
  have : 34 * c ≤ n * c := Nat.mul_le_mul_right c hn
  omega

/-- Main result: in every provincial circunscripción (any S ≥ 2), every poll of n ≥ 34 equal candidaturas
(any c > 0 votes each, no blank votes) admits no lawful attribution of its seats. -/
theorem cannot_fill (S n c : Nat) (hS : 2 ≤ S) (hn : 34 ≤ n) (hc : 0 < c) :
    ¬ ∃ ps, Attribution (equalPoll S n c hS) ps :=
  no_attribution _ (equal_low S n c hS hn hc)

/-- Base case (before the conflict): any poll whose first candidatura reaches 3 % has an attribution. -/
theorem base (p : Poll) (v : Nat) (rest : List Nat) (hv : p.votes = v :: rest) (h : remains p v) :
    ∃ ps, Attribution p ps :=
  ⟨(v, p.seats) :: rest.map (fun w => (w, 0)),
   by simp only [List.map_cons]; rw [fst_pad, hv],
   award_of_pass (remains p) v rest p.seats h⟩

/-- Base instance: one list of four votes and 33 lists of one vote, two seats: the first list
reaches 3 % (3·37 = 111 ≤ 400), so an attribution exists. -/
example : ∃ ps, Attribution ⟨4 :: List.replicate 33 1, 0, 2, by decide⟩ ps :=
  base _ 4 _ rfl (by show 3 * ((4 :: List.replicate 33 1).sum + 0) ≤ 4 * 100; decide)

/-- Instances: smallest province (2 seats) and 37 seats, 34 lists of 10 000 votes. -/
example : ¬ ∃ ps, Attribution (equalPoll 2 34 10000 (by decide)) ps := cannot_fill 2 34 10000 _ (by decide) (by decide)
example : ¬ ∃ ps, Attribution (equalPoll 37 34 10000 (by decide)) ps := cannot_fill 37 34 10000 _ (by decide) (by decide)

/-- Exact, every poll: the seats can be attributed iff at least one candidatura remains in the table. -/
theorem attribution_iff (p : Poll) : (∃ ps, Attribution p ps) ↔ ∃ v ∈ p.votes, remains p v :=
  (award_map_iff (remains p) p.votes p.seats).trans (or_iff_right (by have := p.province; omega))

/-- Exact on equal polls: with n ≥ 1 recipients of c > 0 votes each, it is possible iff n ≤ 33. The planted fault is
the poll one recipient short of the threshold: the seats can be given. -/
theorem equal_iff (S n c : Nat) (hS : 2 ≤ S) (hn : 0 < n) (hc : 0 < c) :
    (∃ ps, Attribution (equalPoll S n c hS) ps) ↔ n ≤ 33 := by
  have e : (equalPoll S n c hS).valid = n * c := by simp [Poll.valid, equalPoll]
  rw [attribution_iff]
  constructor
  · rintro ⟨v, hv, h⟩
    obtain rfl : v = c := List.eq_of_mem_replicate hv
    have := (equal_passes_iff 3 100 n v hc).1 (e ▸ h)
    omega
  · intro h
    refine ⟨c, List.mem_replicate.2 ⟨by omega, rfl⟩, ?_⟩
    unfold remains
    rw [e]
    exact (equal_passes_iff 3 100 n c hc).2 (by omega)

end RDLNP.ES
#print axioms RDLNP.ES.no_attribution
#print axioms RDLNP.ES.all_below_iff
#print axioms RDLNP.ES.cannot_fill
#print axioms RDLNP.ES.base
#print axioms RDLNP.ES.attribution_iff
#print axioms RDLNP.ES.equal_iff
