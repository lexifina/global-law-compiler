-- proof-id: pf-3810da537ff5
import WllLemmas.AwardExact
/-!
RDLN-R lead 2 (19 Dec 2026). Timor-Leste, Lei n.º 6/2006 (Lei Eleitoral para o Parlamento Nacional) as
republished in the annex of Lei n.º 9/2017 (fourth amendment), arts 10 and 13, with Constituição art 93.
Held: leis/2017/9-quarta-alteracao-a-lei-n-o-6-2006-de-28-de-dezembro-lei#ann:anexo/art:13 and /art:10,
constituicao#art:93. Publisher: Jornal da República https://www.mj.gov.tl/jornal/public/docs/2017/serie_1/SERIE_I_NO_17_A.pdf

-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact
namespace RDLNR.TL

/-- One election of the Parlamento Nacional.
art 9 «existe um só círculo eleitoral, equivalente a todo o território nacional»;
art 11 lists of «partidos políticos ou coligações partidárias», one list vote per elector.
`lists`: the valid votes of every list (any number of lists); `blank`: blank votes (any number). -/
structure Poll where
  lists : List Nat
  blank : Nat

/-- 13.2 «do total dos votos válidos, excluídos os votos em branco»: the votes of the lists. -/
def Poll.base (p : Poll) : Nat := p.lists.sum

/-- 13.2 «As listas que obtiverem menos de 4% do total dos votos válidos, excluídos os votos em branco,
não têm direito à atribuição de mandatos.»: a list may receive mandates only if v ≥ 4/100 of the base. -/
def entitled (p : Poll) (v : Nat) : Prop := passes 4 100 p.base v

/-- art 10 «O número total de Deputados é de sessenta e cinco.» -/
def deputies : Nat := 65
/-- Constituição 93.2 «O Parlamento Nacional é constituído por um mínimo de cinquenta e dois e um máximo
de sessenta e cinco deputados.» -/
def constitutionalMinimum : Nat := 52

/-- 13.1 (b)-(c): quotients in «uma série de tantos termos quantos os mandatos atribuídos ao círculo
eleitoral único»; «Os mandatos pertencem às listas a que correspondem os termos da série»; (d) ties.
Whatever the series, order or tie, a conversion of k mandates gives each list a count, uses up k, and
(13.2) gives mandates only to entitled lists. -/
def Conversion (p : Poll) (k : Nat) (ps : List (Nat × Nat)) : Prop :=
  ps.map Prod.fst = p.lists ∧ Award (entitled p) ps k

/-- General theorem, every election: if every list is below 4 %, no conversion attributes any mandate. -/
theorem no_mandate (p : Poll) (low : ∀ v ∈ p.lists, ¬ entitled p v) (k : Nat) (hk : 0 < k) :
    ¬ ∃ ps, Conversion p k ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (entitled p) ps k hk ?_ haw
  intro e he
  apply low
  rw [← hmap]
  exact List.mem_map.2 ⟨e, he, rfl⟩

/-- Consequence: any lawful conversion then elects 0 deputies: neither the 65 of art 10 nor the
constitutional minimum of 52. -/
theorem elected_zero (p : Poll) (low : ∀ v ∈ p.lists, ¬ entitled p v) (k : Nat)
    (h : ∃ ps, Conversion p k ps) : k = 0 ∧ k < constitutionalMinimum ∧ k < deputies := by
  have hk : k = 0 := Nat.eq_zero_of_not_pos (fun hpos => no_mandate p low k hpos h)
  subst hk
  exact ⟨rfl, by decide, by decide⟩

/-- Reachability, sharp: n ≥ 1 lists can all fall below 4 % iff n ≥ 26. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 4 100 vs.sum v) ↔ 26 ≤ n := by
  rw [allFail_iff 4 100 n]
  omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 4 100 vs.sum v) ↔ 26 ≤ n := all_below_exact n

/-- The equal election: n lists with c votes each, b blank votes. -/
def equalPoll (n c b : Nat) : Poll := ⟨List.replicate n c, b⟩

theorem equal_low (n c b : Nat) (hn : 26 ≤ n) (hc : 0 < c) :
    ∀ v ∈ (equalPoll n c b).lists, ¬ entitled (equalPoll n c b) v := by
  intro v hv
  simp only [equalPoll] at hv
  rw [List.eq_of_mem_replicate hv]
  show ¬ 4 * (List.replicate n c).sum ≤ c * 100
  rw [sum_rep]
  have : 26 * c ≤ n * c := Nat.mul_le_mul_right c hn
  omega

/-- Main result: every election with n ≥ 26 equal lists (any c > 0 votes, any blank votes) admits no
conversion of the 65 mandates of art 10, nor of the 52 required by Constituição 93.2, nor of one. -/
theorem cannot_fill (n c b : Nat) (hn : 26 ≤ n) (hc : 0 < c) (k : Nat) (hk : 0 < k) :
    ¬ ∃ ps, Conversion (equalPoll n c b) k ps :=
  no_mandate _ (equal_low n c b hn hc) k hk

theorem cannot_fill_65 (n c b : Nat) (hn : 26 ≤ n) (hc : 0 < c) :
    ¬ ∃ ps, Conversion (equalPoll n c b) deputies ps :=
  cannot_fill n c b hn hc deputies (by decide)

/-- Base case (before the conflict): an election whose first list reaches 4 % has a conversion. -/
theorem base (p : Poll) (v : Nat) (rest : List Nat) (hv : p.lists = v :: rest) (h : entitled p v)
    (k : Nat) : ∃ ps, Conversion p k ps :=
  ⟨(v, k) :: rest.map (fun w => (w, 0)),
   by simp only [List.map_cons]; rw [fst_pad, hv],
   award_of_pass (entitled p) v rest k h⟩

/-- Base instance: one list of five votes and 25 of one vote: 4·30 = 120 ≤ 500. -/
example : ∃ ps, Conversion ⟨5 :: List.replicate 25 1, 0⟩ deputies ps :=
  base _ 5 _ rfl (by show 4 * (5 :: List.replicate 25 1).sum ≤ 5 * 100; decide) deputies

/-- Instance: 26 lists of 30 000 votes each and 1 000 blank votes. -/
example : ¬ ∃ ps, Conversion (equalPoll 26 30000 1000) deputies ps :=
  cannot_fill_65 26 30000 1000 (by decide) (by decide)

/-- Exact, every election and every k: k seats can be given out iff k = 0 or some list passes the gate. -/
theorem conversion_iff (p : Poll) (k : Nat) : (∃ ps, Conversion p k ps) ↔ k = 0 ∨ ∃ v ∈ p.lists, entitled p v :=
  award_map_iff (entitled p) p.lists k

/-- Exact on equal polls: with n ≥ 1 recipients of c > 0 votes each, it is possible iff n ≤ 25. The planted fault is
the poll one recipient short of the threshold: the seats can be given. -/
theorem equal_iff (n c b k : Nat) (hn : 0 < n) (hc : 0 < c) (hk : 0 < k) :
    (∃ ps, Conversion (equalPoll n c b) k ps) ↔ n ≤ 25 := by
  have e : (equalPoll n c b).base = n * c := sum_rep n c
  rw [conversion_iff, or_iff_right (Nat.ne_of_gt hk)]
  constructor
  · rintro ⟨v, hv, h⟩
    obtain rfl : v = c := List.eq_of_mem_replicate hv
    have := (equal_passes_iff 4 100 n v hc).1 (e ▸ h)
    omega
  · intro h
    refine ⟨c, List.mem_replicate.2 ⟨by omega, rfl⟩, ?_⟩
    unfold entitled
    rw [e]
    exact (equal_passes_iff 4 100 n c hc).2 (by omega)

end RDLNR.TL
#print axioms RDLNR.TL.no_mandate
#print axioms RDLNR.TL.elected_zero
#print axioms RDLNR.TL.all_below_iff
#print axioms RDLNR.TL.cannot_fill_65
#print axioms RDLNR.TL.base
#print axioms RDLNR.TL.conversion_iff
#print axioms RDLNR.TL.equal_iff
