-- proof-id: pf-3de90114cddd
import WllLemmas.Distinct
/-!
IMPROVER #12 (19 Dec 2026). İnönü Üniversitesi İlaç Uygulama ve Araştırma Merkezi Yönetmeliği
(mevzuat no 38383), art 8(2) and art 10(1),(3); official text re-read 19 Dec (mevzuat.gov.tr,
no amendment marks). The first version of this proof added the constants 1 + 2 + 3 and compared them with 5.

What this version adds:
* A. every person type and every holder map: five members need one person in two listed posts
     (the original assumed separate holders and added constants);
* B. exact overlap set: five iff exactly one of the three appointees is the director or a deputy;
* C. minimal pairs: one deputy (vacancy) gives five, the two deputies art 8(2) orders give six;
     a counted rector gives seven;
* D. consequence: art 10(3) quorum 'üye tam sayısının salt çoğunluğu' separates the readings at a
     meeting of exactly three.
Standard axioms only, no sorry.
-/
namespace Improver12
open WllLemmas.Distinct

/-- Listed posts of art 10(1): Müdür, müdür yardımcıları (two, art 8(2)), three appointees. -/
inductive Post | director | deputy1 | deputy2 | app1 | app2 | app3
  deriving DecidableEq, Repr

def posts : List Post := [.director, .deputy1, .deputy2, .app1, .app2, .app3]
/-- Same list with one deputy post (a vacancy, or a one-deputy text). -/
def postsOneDeputy : List Post := [.director, .deputy1, .app1, .app2, .app3]

theorem posts_pairwise : posts.Pairwise (· ≠ ·) := by decide
theorem postsOne_pairwise : postsOneDeputy.Pairwise (· ≠ ·) := by decide

/-- 'toplam beş üyeden oluşur' -/
def printedTotal : Nat := 5

/-- A. Any person type, any holder map: the members never exceed six; with separate holders they
are exactly six; five (the printed total) only if one person holds two listed posts. -/
theorem A_le_six {α : Type} [DecidableEq α] (h : Post → α) :
    (members posts h).length ≤ 6 := by
  have := length_distinct_le (posts.map h)
  simpa [members, posts] using this

theorem A_separate_six {α : Type} [DecidableEq α] (h : Post → α)
    (sep : ∀ p q, p ≠ q → h p ≠ h q) : (members posts h).length = 6 := by
  have := members_of_separate posts posts_pairwise h sep
  simpa [posts] using this

/-- Any total below six needs it, not only the printed five. -/
theorem A_fewer_needs_dual {α : Type} [DecidableEq α] (h : Post → α)
    (fewer : (members posts h).length < 6) :
    ∃ p ∈ posts, ∃ q ∈ posts, p ≠ q ∧ h p = h q := shared_of_fewer posts posts_pairwise h fewer

theorem A_five_needs_dual {α : Type} [DecidableEq α] (h : Post → α)
    (five : (members posts h).length = printedTotal) :
    ∃ p ∈ posts, ∃ q ∈ posts, p ≠ q ∧ h p = h q := A_fewer_needs_dual h (by rw [five]; decide)

theorem A_separate_never_printed {α : Type} [DecidableEq α] (h : Post → α)
    (sep : ∀ p q, p ≠ q → h p ≠ h q) : (members posts h).length ≠ printedTotal := by
  rw [A_separate_six h sep]; decide

/-- B. Exact overlap set. Persons coded in Fin 6: director 0, deputies 1 and 2 (three different
people: two deputies, 'iki kişi', neither the director); the appointees are any three different
people a1 a2 a3. Fin 6 loses nothing: the member count depends only on which posts share a holder,
and every such pattern has a representative here. -/
def hold (a1 a2 a3 : Fin 6) : Post → Fin 6
  | .director => 0 | .deputy1 => 1 | .deputy2 => 2
  | .app1 => a1 | .app2 => a2 | .app3 => a3

def exOfficio (a : Fin 6) : Nat := if a.val < 3 then 1 else 0

theorem B_count : ∀ a1 a2 a3 : Fin 6, a1 ≠ a2 → a1 ≠ a3 → a2 ≠ a3 →
    (members posts (hold a1 a2 a3)).length
      + (exOfficio a1 + exOfficio a2 + exOfficio a3) = 6 := by decide

theorem B_five_iff : ∀ a1 a2 a3 : Fin 6, a1 ≠ a2 → a1 ≠ a3 → a2 ≠ a3 →
    ((members posts (hold a1 a2 a3)).length = printedTotal ↔
      exOfficio a1 + exOfficio a2 + exOfficio a3 = 1) := by decide

/-- Witness of the only consistent shape: deputy 1 is also appointee 1. -/
theorem B_witness : (members posts (hold 1 3 4)).length = 5 := by decide

/-- C. Minimal pairs. -/
theorem C_one_deputy_five_listed {α : Type} [DecidableEq α] (h : Post → α)
    (sep : ∀ p ∈ postsOneDeputy, ∀ q ∈ postsOneDeputy, p ≠ q → h p ≠ h q) :
    (members postsOneDeputy h).length = printedTotal := by
  have := members_of_separate_listed postsOneDeputy postsOne_pairwise h sep
  simpa [postsOneDeputy, printedTotal] using this

theorem C_one_deputy_five {α : Type} [DecidableEq α] (h : Post → α)
    (sep : ∀ p q, p ≠ q → h p ≠ h q) : (members postsOneDeputy h).length = printedTotal := by
  exact C_one_deputy_five_listed h fun p _ q _ => sep p q

def seatsWithRector (countRector : Bool) : Nat := posts.length + (if countRector then 1 else 0)
theorem C_rector : seatsWithRector false = 6 ∧ seatsWithRector true = 7 := by decide

/-- D. Art 10(3): 'üye tam sayısının salt çoğunluğuyla toplanır'. -/
def quorum (full : Nat) : Nat := full / 2 + 1
def quorate (full present : Nat) : Bool := decide (quorum full ≤ present)

theorem D_three_separates : quorate printedTotal 3 = true ∧ quorate 6 3 = false := by decide
/-- Exactly three present is the only attendance on which the two full numbers differ, for every attendance. -/
theorem D_only_three (p : Nat) : quorate printedTotal p ≠ quorate 6 p ↔ p = 3 := by
  unfold quorate quorum printedTotal
  rw [Ne, decide_eq_decide]; omega

#print axioms A_five_needs_dual
#print axioms A_separate_never_printed
#print axioms B_five_iff
#print axioms C_one_deputy_five
#print axioms D_only_three
end Improver12
