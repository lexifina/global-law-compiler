-- proof-id: pf-2e9f84071ef3
import WllLemmas.MandatoryRoster
namespace Iasi
-- Art 1 “Se aprobă repartizarea ... finanțate de la bugetul de stat ... anul universitar 2008-2009”
-- Art 8 “alocate de Ministerul Educației, Cercetării și Tineretului prin prezentul ordin”
-- Art 3 “pentru ciclul de studii universitare de licență”; Annex 1 “30 Universitatea de Științe Agricole și Medicină Veterinară”
inductive Stage where | ministry | senate | intake deriving DecidableEq
structure Case where
  year : Nat -- starting year
  stage : Stage
  cycle : Nat -- 1 = licență
  funding : Bool -- state-funded
  row : Nat

def applies (c : Case) := c.year = 2008 ∧ c.stage = .ministry ∧ c.cycle = 1 ∧ c.funding = true ∧ c.row = 30
def published : Case := ⟨2008,.ministry,1,true,30⟩
-- A1 “Total locuri licență repar- tizate ... din care pen- tru romi” / “TOTAL GENERAL ... 62000 493”
-- Art 3 “Din totalul locurilor repartizate, 493 de locuri sunt destinate admiterii unor tineri din etnia romilor.”
-- Last two cells of every row in prereg/A1.md, transcribed by script in order.
def counts : List (Nat × Nat) := [(4750, 7), (2100, 3), (265, 1), (910, 2), (4460, 60), (790, 3), (2650, 15), (160, 4), (205, 1), (154, 1), (172, 2), (547, 12), (536, 5), (506, 3), (524, 15), (600, 3), (2800, 18), (2400, 2), (790, 2), (4800, 60), (560, 2), (169, 1), (130, 1), (1350, 18), (123, 0), (2980, 25), (357, 2), (1812, 15), (2950, 3), (462, 2), (3360, 30), (600, 2), (300, 1), (1638, 23), (650, 3), (900, 16), (912, 14), (340, 7), (1680, 12), (878, 10), (965, 16), (385, 13), (462, 25), (440, 1), (50, 1), (2800, 4), (600, 1), (2012, 25), (560, 1), (249, 0), (0, 0), (40, 0), (611, 0), (125, 0), (40, 0), (381, 0), (10, 0)]
-- Row 30 “0 37 0 0 0 0 0 0 0 0 247 84 0 92 0 0 462 2”
-- Field order as printed; Annex 5 sheet 30 independently numbers fields 1–16.
def sizes : List Nat := [0,37,0,0,0,0,0,0,0,0,247,84,0,92,0,0]
def totals := (counts.map Prod.fst).sum = 62000 ∧ (counts.map Prod.snd).sum = 493 ∧
    counts.all (fun r => decide (r.2 ≤ r.1)) = true ∧ counts[29]? = some (462,2)
-- Place IDs arbitrary; subset tag, not extra field. No cross-field separation required.
def base (c : Case) (places tags : List Nat) (groups : List (List Nat)) :=
  applies c ∧ totals ∧ places.Nodup ∧ places.length = 462 ∧ tags.Nodup ∧ tags.length = 2 ∧
  tags ⊆ places ∧ groups.map List.length = sizes ∧ ∀ g ∈ groups, g.Nodup ∧ g ⊆ places
-- Art 3 “se repartizează pe instituții de învățământ superior de stat și pe domenii fundamentale de știință, artă și cultură, conform anexei nr. 1”
def complete (p : List Nat) (g : List (List Nat)) := ∀ x ∈ p, x ∈ g.flatten
-- independent witness to all numerical constraints before applying the coverage duty
def trial : List (List Nat) := [[],List.range' 0 37,[],[],[],[],[],[],[],[],List.range' 37 247,
  List.range' 284 84,[],List.range' 368 92,[],[]]
theorem attainable : base published (List.range 462) [460,461] trial := by
  refine ⟨by simp [applies,published], by unfold totals; decide, List.nodup_range, List.length_range, by decide,
    rfl, ?_, ?_, ?_⟩
  · intro x hx; simp at hx; simp; omega
  · simp [trial,sizes]
  · intro g hg
    simp [trial] at hg
    rcases hg with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> constructor
    all_goals first | exact List.nodup_range' .. | simp | skip
    all_goals intro x hx; simp [List.mem_range'] at hx; simp; omega

/-- Only the printed field sizes and more than 460 different places are used: no year, stage, tag or field content. -/
theorem fields_hold (g : List (List Nat)) (fields : g.map List.length = sizes) : g.flatten.length = 460 := by
  rw [List.length_flatten, fields]; decide

theorem obstruction_any (p : List Nat) (g : List (List Nat)) (uniq : p.Nodup) (n : 460 < p.length)
    (fields : g.map List.length = sizes) : ¬ complete p g :=
  WllLemmas.MandatoryRoster.excess p 460 uniq n g.flatten (Nat.le_of_eq (fields_hold g fields))

/-- Nor do smaller fields help: any fields that together print at most 460 places leave one out. -/
theorem obstruction_upto (p : List Nat) (g : List (List Nat)) (uniq : p.Nodup) (n : 460 < p.length)
    (fields : (g.map List.length).sum ≤ 460) : ¬ complete p g :=
  WllLemmas.MandatoryRoster.excess p 460 uniq n g.flatten (by rw [List.length_flatten]; exact fields)

theorem obstruction (c : Case) (p t : List Nat) (g : List (List Nat))
    (h : base c p t g) (duty : complete p g) : False := by
  obtain ⟨_,_,uniq,n,_,_,_,fields,_⟩ := h
  exact obstruction_any p g uniq (by omega) fields duty

theorem asIssued : ¬ complete (List.range 462) trial :=
  obstruction published _ _ _ attainable
#print axioms attainable
#print axioms obstruction
#print axioms asIssued
/-- Exact need: whatever the places, the fields printed in row 30 hold 460 entries, so at least two of the 462 places
are in no field. The planted fault is a row of 460. -/
theorem left_over (c : Case) (p t : List Nat) (g : List (List Nat)) (h : base c p t g) :
    g.flatten.length = 460 ∧ p.length = g.flatten.length + 2 := by
  have e := fields_hold g h.2.2.2.2.2.2.2.1
  exact ⟨e, by rw [e]; exact h.2.2.2.1⟩
theorem covered_control : complete (List.range 460) trial := by
  intro x hx
  have hx := List.mem_range.1 hx
  simp only [trial, List.mem_flatten]
  by_cases a : x < 37
  · exact ⟨List.range' 0 37, by simp, List.mem_range'_1.2 (by omega)⟩
  by_cases b : x < 284
  · exact ⟨List.range' 37 247, by simp, List.mem_range'_1.2 (by omega)⟩
  by_cases d : x < 368
  · exact ⟨List.range' 284 84, by simp, List.mem_range'_1.2 (by omega)⟩
  · exact ⟨List.range' 368 92, by simp, List.mem_range'_1.2 (by omega)⟩
end Iasi
#print axioms Iasi.left_over
#print axioms Iasi.covered_control
