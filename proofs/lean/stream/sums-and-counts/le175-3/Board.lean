-- proof-id: pf-e01517e0db08
-- İnönü, 38383, p:023qzvh97. Full separate officeholders, ordinary term.
namespace Board
-- Art 8(1) “Müdür; ... Rektör tarafından üç yıl süreyle görevlendirilir.”
-- Art 10(1) “Yönetim Kurulu; Müdür, müdür yardımcıları,”
def director : Nat := 1
-- Art 8(2) “iki kişi müdür yardımcısı olarak görevlendirilir.”
def deputies : Nat := 2
-- Art 10(1) “ilgili öğretim elemanları arasından Müdürün önerisiyle
-- Rektör tarafından görevlendirilen üç üye”
def faculty : Nat := 3
-- Art 10(1) “olmak üzere toplam beş üyeden oluşur.”
def sizeOK (n : Nat) : Prop := n = 5
-- “Rektör Kurulun doğal üyesidir ve gerektiğinde Kurula başkanlık eder.”
-- Test both a supernumerary rector and an ordinary counted rector.
def seats (countRector : Bool) :=
  director + deputies + faculty + (if countRector then 1 else 0)
theorem mismatch : seats false = 6 ∧ seats true = 7 ∧
    ∀ r, ¬ sizeOK (seats r) := by
  refine ⟨rfl, rfl, ?_⟩
  intro r
  cases r <;> unfold sizeOK <;> decide
#print axioms mismatch
end Board
