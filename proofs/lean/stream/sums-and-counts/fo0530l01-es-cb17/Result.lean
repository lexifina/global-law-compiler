-- proof-id: pf-a195b4ca18c9
import Poll
import WllLemmas.NoRecipient
-- Preconditions before adding any seat duties. No fallback via L80/84 (constituted,
-- uninterrupted), L181 «no se presenten candidaturas» (municipal anyway), L113
-- invalidation, or CB25 «fallecimiento o renuncia». No resignations or replacements.
def base (c : Call) (r : Resident) (p : Bool → Party) (t : Table) (m n : Nat) : Prop :=
  c.law ∧ c.clean ∧ r.stands ∧ (∀ b, filed (p b)) ∧
  (∀ b d i j, i < (p b).regulars + (p b).reserves → j < (p d).regulars + (p d).reserves →
    serial b i = serial d j → b = d ∧ i = j) ∧
  staff r t ∧ fits t m n ∧
  (∀ b, 0 < votes t n b) ∧ 0 < total t n
-- First section contains candidate serials 0..34,45..79 plus reserves 35..39,80..84;
-- representatives and deputies 90..93. Alphabetic voter slots need not follow list rank,
-- but this is one possible order. No other posts, parties, candidates or disqualifications.
theorem lawful : base exampleCall ordinary paperwork sample 102 500 := by
  refine ⟨by unfold Call.law; decide, by unfold Call.clean; decide, by unfold Resident.stands Resident.voter; decide, accepted, ?_, by unfold staff; decide, ?_, ?_, by decide⟩
  · intro b d i j hi hj; exact separate b d i j (by change i < 35+5 at hi; omega)
      (by change j < 35+5 at hj; omega)
  · unfold fits stocks boxes; simp only [List.length_append, List.length_replicate]; decide
  · intro b; cases b <;> decide
#print axioms lawful
-- Statute 10 «El Parlamento será elegido» «El Parlamento electo será convocado»;
-- CB17.1 «integrado por treinta y cinco diputados elegidos» and .2 «La atribución
-- de escaños se hará ... 163.1, letras b), c), d) y e)»; L163 «Los escaños se
-- atribuyen a las candidaturas que obtengan los cocientes mayores en el cuadro».
-- Project to the parties of persons actually elected. Even one is necessary;
-- Statute 12.1 «elegirá de entre sus miembros un Presidente y la Mesa»;
-- no assumption that every seat stays filled. Empty output cannot elect a Parliament.
def elected (a : List Bool) : Prop := 0 < a.length
-- L163 «restantes candidaturas»; «Cuando en la relación de cocientes coincidan dos»;
-- «candidatos incluidos en ella». Ranking, tie and order impose further restrictions:
-- even if all those are relaxed every entry must come from a remaining list.
-- CB17.3 «No se tendrán en cuenta ... al menos, el 5 por 100 de los votos válidos emitidos».
def barrier := 5
def admissibleAwards (t : Table) (n : Nat) (a : List Bool) :=
  ∀ b ∈ a, barrier * total t n ≤ 100 * votes t n b
-- This stronger obstruction works for any count of identical tables and any two lists.
theorem obstruction (t : Table) (n bound : Nat) (h : ∀ b, votes t n b ≤ bound)
    (low : 100 * bound < barrier * total t n) (a : List Bool) :
    ¬ (elected a ∧ admissibleAwards t n a) := by
  intro pair
  exact WllLemmas.NoRecipient.impossible (votes t n) (total t n) 100 barrier bound h low a pair.1 pair.2
-- Same poll: without exclusion all 35 awards are arithmetically possible. L163.1(c)
-- «por 1, 2, 3 ... hasta un número igual al de escaños». Exact cutoff certificate:
-- last selected quotient above 180 and first omitted below it on each list; all
-- other comparisons follow from increasing divisors. No tie at the seat boundary.
def cut (t : Table) (n : Nat) (b : Bool) (k : Nat) :=
  ∀ j : Nat, 0 < j → j ≤ seats → ((j ≤ k → 180*j < votes t n b) ∧
    (k < j → votes t n b < 180*j))
def restored := List.replicate 33 false ++ List.replicate 2 true
theorem withoutFloor : restored.length = seats ∧ cut sample 500 false 33 ∧
    cut sample 500 true 2 ∧ (∀ b ∈ restored, 0 * total sample 500 ≤ 100 * votes sample 500 b) := by
  refine ⟨by decide, ?_, ?_, fun b _ => by simp⟩ <;>
    intro j hj _ <;> simp [votes,sample] <;> omega
#print axioms obstruction
#print axioms withoutFloor
theorem fault : base exampleCall ordinary paperwork sample 102 500 ∧
    total sample 500 = 250000 ∧ votes sample 500 false = 6000 ∧ votes sample 500 true = 500 ∧
    ∀ a, ¬ (elected a ∧ admissibleAwards sample 500 a) := by
  exact ⟨lawful,rfl,rfl,rfl,obstruction sample 500 6000 (by intro b; cases b <;> decide) (by decide)⟩
#print axioms fault
/-- Exact, any table and any number of them: some seat can be given iff one of the two lists reaches the barrier. -/
theorem award_iff (t : Table) (n : Nat) :
    (∃ a, elected a ∧ admissibleAwards t n a) ↔ ∃ b, barrier * total t n ≤ 100 * votes t n b := by
  constructor
  · rintro ⟨a, ha, h⟩
    match a, ha, h with
    | b :: _, _, h => exact ⟨b, h b (by simp)⟩
  · rintro ⟨b, h⟩
    exact ⟨[b], by simp [elected], fun c hc => by rw [List.mem_singleton.1 hc]; exact h⟩
/-- Control at the edge: 25 votes of 500 at each table are exactly five per cent and a seat can be given; with 24 of 500
none can. -/
theorem edge_control : (∃ a, elected a ∧ admissibleAwards { sample with left := 25, right := 1, empty := 474 } 500 a) ∧
    ¬ ∃ a, elected a ∧ admissibleAwards { sample with left := 24, right := 1, empty := 475 } 500 a := by
  rw [award_iff, award_iff]; decide
#print axioms award_iff
#print axioms edge_control
