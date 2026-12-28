-- proof-id: pf-d31a0f8e77f3
import WllLemmas.MandatoryRoster
import WllLemmas.Distinct
-- Maltepe RG 32557, original composition, not attendance. IDs denote persons.
structure Facts where
  -- 22 “yayımı tarihinde yürürlüğe girer”: years relative to publication
  year : Nat
  -- 4 “Dekan: Maltepe Üniversitesi Tıp Fakültesi Dekanını”
  dean : Nat
  -- 10 “Dekan, Müdür, Tıbbi Direktör, İdari Müdür” (4 singular definitions)
  director : Nat
  medical : Nat
  admin : Nat
  -- 8,10 “Merkezin faaliyet alanlarıyla ilgili çalışmaları olan Üniversitenin öğretim üyeleri”
  faculty : List Nat
  related : List Nat
  -- 15 “tıp fakültesinin doktor öğretim üyeleri arasından”
  medicineDoctors : List Nat
  -- 14,15 “Müdürün önerisi ve Mütevelli Heyeti Başkanının onayı”
  proposed : List Nat
  approved : List Nat
  -- 8 “Mütevelli Heyeti Başkanı tarafından iki yıl süreyle görevlendirilir”
  -- 14 “iki yıllık bir süre için”; 15 “iki yıl süreyle”
  -- 10 “Mütevelli Heyeti Başkanı tarafından iki yıllığına görevlendirilen iki üye”
  chairActs : List (Nat × Nat × Nat) -- person, start year, duration
  pair : List Nat
  -- 10 “görevinden alınabilir veya yerine başka biri görevlendirilebilir”
  removed : List Nat

def active (f : Facts) (p : Nat) :=
  f.chairActs.any (fun (x,s,d) => x == p && d == 2 && s ≤ f.year && f.year < s+d) &&
    !f.removed.contains p

def academic (f : Facts) (p : Nat) :=
  f.faculty.contains p && f.related.contains p && active f p
-- Ordinary formation with all directors in term: 15 “Müdürün görevi sona erdiğinde
-- Tıbbi Direktörün görevi de sona erer.” No acting chair required in this example.
def regular (f : Facts) : Bool :=
  academic f f.director && f.medicineDoctors.contains f.medical &&
  f.faculty.contains f.medical && [f.admin,f.medical].all (fun p =>
    f.proposed.contains p && f.approved.contains p && active f p) &&
  f.pair.all (academic f)
-- 10(1) “Dekan, Müdür, Tıbbi Direktör, İdari Müdür ile ... iki üye olmak üzere”
def named (f : Facts) := [f.dean,f.director,f.medical,f.admin] ++ f.pair
-- 10(2) “Müdürün olmadığı durumlarda müdür yardımcısı başkanlığa vekâlet eder.”
-- Upper envelope even allowing any replacement per post and any vacancies.
def within (f : Facts) (board : List Nat) :=
  f.pair.length ≤ 2 ∧ ∀ p ∈ board, p ∈ named f
-- 10 “toplam yedi kişiden oluşur” counts persons, not post labels.
def total (board : List Nat) := board.Nodup ∧ board.length = 7

def exampleFacts : Facts := ⟨0, 1,2,3,4,[1,2,3,5,6],[2,5,6],[3],[3,4],[3,4],
  [(2,0,2),(3,0,2),(4,0,2),(5,0,2),(6,0,2)],[5,6],[]⟩

theorem base : regular exampleFacts = true ∧ exampleFacts.pair.length = 2 ∧
    (named exampleFacts).Nodup ∧ within exampleFacts (named exampleFacts) := by
  refine ⟨by decide, rfl, by decide, by decide, ?_⟩
  exact fun p hp => hp

theorem conflict (f : Facts) (board : List Nat) (w : within f board) (t : total board) : False := by
  have b : (named f).length ≤ 6 := by
    have h := w.1
    simp [named]
    omega
  apply WllLemmas.MandatoryRoster.excess board 6 t.1 _ (named f) b w.2
  rw [t.2]; decide

theorem witness : ¬ total (named exampleFacts) := conflict _ _ base.2.2.2
#print axioms base
#print axioms conflict
#print axioms witness

/-- Exact on the example: a board of n different people from the listed offices exists iff n ≤ 6, so seven never fit.
The planted fault is the size six. -/
theorem size_iff (n : Nat) :
    (∃ board, within exampleFacts board ∧ board.Nodup ∧ board.length = n) ↔ n ≤ 6 := by
  constructor
  · rintro ⟨board, w, d, rfl⟩
    exact (List.Nodup.length_le_of_subset d w.2 : board.length ≤ (named exampleFacts).length)
  · intro h
    refine ⟨(named exampleFacts).take n, ⟨Nat.le_of_eq base.2.1, fun p hp => List.mem_of_mem_take hp⟩,
      base.2.2.1.sublist (List.take_sublist _ _), ?_⟩
    rw [List.length_take]
    exact Nat.min_eq_left h
#print axioms size_iff

/-- Exact for any facts with at most two appointed members: n iff the listed offices name n different people. -/
theorem size_any_iff (f : Facts) (h : f.pair.length ≤ 2) (n : Nat) :
    (∃ board, within f board ∧ board.Nodup ∧ board.length = n) ↔ n ≤ (WllLemmas.Distinct.distinct (named f)).length := by
  rw [← WllLemmas.Distinct.board_iff]
  constructor
  · rintro ⟨b, w, d, l⟩; exact ⟨b, d, l, w.2⟩
  · rintro ⟨b, d, l, w⟩; exact ⟨b, ⟨h, w⟩, d, l⟩
#print axioms size_any_iff

/-- The same count in Kafkas University regulation 46301 of 2026, art. 12(1): the director, two deputy directors (art. 8(2)
"iki öğretim elemanı") and five appointed members, "toplam dokuz üyeden oluşur". No board of nine different people comes
from these eight places; eight is possible (control). -/
theorem kafkas (director : Nat) (deputies appointed : List Nat) (d : deputies.length ≤ 2) (a : appointed.length ≤ 5) :
    ¬ ∃ board : List Nat, board.Nodup ∧ board.length = 9 ∧ ∀ p ∈ board, p ∈ director :: (deputies ++ appointed) := by
  rintro ⟨board, nd, len, sub⟩
  have := List.Nodup.length_le_of_subset nd sub
  simp only [List.length_cons, List.length_append] at this; omega
theorem kafkas_eight : ∃ board : List Nat, board.Nodup ∧ board.length = 8 ∧
    ∀ p ∈ board, p ∈ 0 :: ([1,2] ++ [3,4,5,6,7]) := ⟨[0,1,2,3,4,5,6,7], by decide⟩
/-- Exact for the Kafkas board: n members iff the director, deputies and appointed members are n different people. -/
theorem kafkas_iff (director : Nat) (deputies appointed : List Nat) (n : Nat) :
    (∃ board : List Nat, board.Nodup ∧ board.length = n ∧ ∀ p ∈ board, p ∈ director :: (deputies ++ appointed)) ↔
      n ≤ (WllLemmas.Distinct.distinct (director :: (deputies ++ appointed))).length := WllLemmas.Distinct.board_iff _ n
#print axioms kafkas_iff
#print axioms kafkas
#print axioms kafkas_eight
