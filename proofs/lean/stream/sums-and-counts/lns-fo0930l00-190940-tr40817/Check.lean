-- proof-id: pf-d31a0f8e77f3
import WllLemmas.MandatoryRoster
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
