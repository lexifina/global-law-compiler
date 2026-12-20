-- proof-id: pf-ccc0c3b0819f
import WllLemmas.ShareGate
/-!
RDLN-R lead 1 (19 Dec 2026). Mexico, Constitución Política de los Estados Unidos Mexicanos (CPEUM)
arts 52 and 54, Cámara de Diputados: the 200 deputies of representación proporcional (RP).
Held keys p:029en1p8d (art 54), p:029ep0d62 (art 52), p:01mn0pne5 (LGIPE art 16), art 63 (RP vacancies).
Publisher: https://www.diputados.gob.mx/LeyesBiblio/pdf/CPEUM.pdf (held mexico-law: art 54 text in force

Core Lean 4.35.0, no Mathlib; shared lemma WllLemmas.ShareGate.
-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor
namespace RDLNR.MX

/-- One federal election of deputies.
54 I «Un partido político, para obtener el registro de sus listas regionales, deberá acreditar que participa
con candidatos a diputados por mayoría relativa en por lo menos doscientos distritos uninominales»:
`lists` holds the votes of every party whose regional lists are registered (any number of parties).
`other`: any other valid votes (e.g. for independent candidates); any number, including none. -/
structure Poll where
  lists : List Nat
  other : Nat

/-- 54 II «del total de la votación válida emitida para las listas regionales»: list votes plus any
other valid votes (other votes only lower every share). -/
def Poll.valid (p : Poll) : Nat := p.lists.sum + p.other

/-- 54 II «Todo partido político que alcance por lo menos el tres por ciento del total de la votación
válida emitida para las listas regionales de las circunscripciones plurinominales, tendrá derecho a que le
sean atribuidos diputados según el principio de representación proporcional»: exact comparison. -/
def entitled (p : Poll) (v : Nat) : Prop := passes 3 100 p.valid v

/-- 52 «así como por 200 diputadas y diputados que serán electos según el principio de representación
proporcional»; 54 «La elección de los 200 diputados según el principio de representación proporcional». -/
def rpSeats : Nat := 200

/-- 54 III «Al partido político que cumpla con las dos bases anteriores ... le serán asignados por el
principio de representación proporcional ... el número de diputados de su lista regional que le corresponda»;
54 VI remaining seats go only «a los demás partidos políticos con derecho a ello»; LGIPE 16-17 (cociente
natural, resto mayor). Whatever the formula, caps (IV, V), circunscripción split or order, an assignment of
S seats gives each registered party a seat count, uses up S, and gives seats only to entitled parties. -/
def Assignment (p : Poll) (S : Nat) (ps : List (Nat × Nat)) : Prop :=
  ps.map Prod.fst = p.lists ∧ Award (entitled p) ps S

/-- General theorem, every election (any number of parties, any votes, any other valid votes): if every
party is below 3 %, not even one RP seat can be assigned (any S > 0, in particular the 200 of art 52). -/
theorem no_assignment (p : Poll) (low : ∀ v ∈ p.lists, ¬ entitled p v) (S : Nat) (hS : 0 < S) :
    ¬ ∃ ps, Assignment p S ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (entitled p) ps S hS ?_ haw
  intro e he
  apply low
  rw [← hmap]
  exact List.mem_map.2 ⟨e, he, rfl⟩

/-- Reachability, sharp: with no other valid votes, n ≥ 1 parties can all fall below 3 % iff n ≥ 34. -/
theorem all_below_iff (n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 3 100 vs.sum v) ↔ 34 ≤ n := by
  rw [allFail_reachable_iff 3 100 n hn]
  omega

/-- The equal election: n parties with c votes each, no other valid votes. -/
def equalPoll (n c : Nat) : Poll := ⟨List.replicate n c, 0⟩

theorem equal_low (n c : Nat) (hn : 34 ≤ n) (hc : 0 < c) :
    ∀ v ∈ (equalPoll n c).lists, ¬ entitled (equalPoll n c) v := by
  intro v hv
  simp only [equalPoll] at hv
  rw [List.eq_of_mem_replicate hv]
  show ¬ 3 * ((List.replicate n c).sum + 0) ≤ c * 100
  rw [sum_rep]
  have : 34 * c ≤ n * c := Nat.mul_le_mul_right c hn
  omega

/-- Main result: every election with n ≥ 34 parties of equal vote (any c > 0) admits no assignment of
the 200 RP seats of art 52, nor of any positive number of them. -/
theorem cannot_fill (n c : Nat) (hn : 34 ≤ n) (hc : 0 < c) (S : Nat) (hS : 0 < S) :
    ¬ ∃ ps, Assignment (equalPoll n c) S ps :=
  no_assignment _ (equal_low n c hn hc) S hS

theorem cannot_fill_200 (n c : Nat) (hn : 34 ≤ n) (hc : 0 < c) :
    ¬ ∃ ps, Assignment (equalPoll n c) rpSeats ps :=
  cannot_fill n c hn hc rpSeats (by decide)

/-- Base case (before the conflict): an election whose first party reaches 3 % has an assignment. -/
theorem base (p : Poll) (v : Nat) (rest : List Nat) (hv : p.lists = v :: rest) (h : entitled p v)
    (S : Nat) : ∃ ps, Assignment p S ps :=
  ⟨(v, S) :: rest.map (fun w => (w, 0)),
   by simp only [List.map_cons]; rw [fst_pad, hv],
   award_of_pass (entitled p) v rest S h⟩

/-- Base instance: one party of four votes and 33 of one vote: 3·37 = 111 ≤ 400, so 200 seats can go. -/
example : ∃ ps, Assignment ⟨4 :: List.replicate 33 1, 0⟩ rpSeats ps :=
  base _ 4 _ rfl (by show 3 * ((4 :: List.replicate 33 1).sum + 0) ≤ 4 * 100; decide) rpSeats

/-- Instance: 34 parties of 1 000 000 votes each. -/
example : ¬ ∃ ps, Assignment (equalPoll 34 1000000) rpSeats ps :=
  cannot_fill_200 34 1000000 (by decide) (by decide)

end RDLNR.MX
#print axioms RDLNR.MX.no_assignment
#print axioms RDLNR.MX.all_below_iff
#print axioms RDLNR.MX.cannot_fill_200
#print axioms RDLNR.MX.base
