-- proof-id: pf-a69352bf8699
import WllLemmas.BoardSize
-- İnönü, Niyazî-i Mısrî Centre, regulation 15766. IDs denote people.
namespace Misri
-- Art 8(1) “Üniversitede tam zamanlı görev yapan ve Merkezin faaliyet alanlarıyla
-- ilgili çalışmaları olan öğretim üyeleri arasından” and 10(1) “Müdür, müdür yardımcıları”.
-- Fix a qualified full-time director outside the five named units.
def director : Nat := 0
-- Art 8(2) “Üniversitede görev yapan ve Merkezin faaliyet alanlarıyla ilgili
-- çalışmaları olan öğretim elemanları arasından iki kişi en çok üç yıl için
-- müdür yardımcısı olarak görevlendirilir.” Two qualified staff outside those units.
def deputies : List Nat := [1, 2]
-- Art 10(1) “İlahiyat Fakültesi İslam Mezhepleri Tarihi Anabilim Dalı,
-- Tasavvuf Anabilim Dalı, Din Sosyolojisi Anabilim Dalı, Eğitim Fakültesi Türkçe
-- Eğitimi Bölümü ve Fen-Edebiyat Fakültesi Eski Türk Edebiyatı Anabilim Dalı”
-- One eligible nominee per named unit in that order; no cross-appointments.
def nominees : List Nat := [3, 4, 5, 6, 7]
-- Art 10(1) “öğretim üyeleri/elemanları arasından Müdürün önerisiyle Rektör
-- tarafından görevlendirilen birer kişi” plus the director and both deputies above.
-- Art 10(3) “Rektör kurulun doğal üyesidir” – test both counting conventions.
def required (countRector : Bool) : List Nat :=
  [director] ++ deputies ++ nominees ++ (if countRector then [8] else [])
-- Art 10(1) “olmak üzere toplam yedi kişiden oluşur.”
def sizeDuty (board : List Nat) : Prop := board.length = 7
-- Allow any order and even extra people: all required people must sit.
theorem conflict (countRector : Bool) :
    (required countRector).Nodup ∧
    ∀ board : List Nat, required countRector ⊆ board → ¬ sizeDuty board := by
  have distinct : (required countRector).Nodup := by cases countRector <;> decide
  refine ⟨distinct, ?_⟩
  intro board seated exactSize
  have h := List.Nodup.length_le_of_subset distinct seated
  have excess : 7 < (required countRector).length := by cases countRector <;> decide
  unfold sizeDuty at exactSize
  omega
#print axioms conflict
/-- Exact: a board of n different people seating everyone art 10(1) names exists iff n ≥ 8 (n ≥ 9 with the rector
counted). The planted fault is the size eight: with it the board exists. -/
theorem size_iff (countRector : Bool) (n : Nat) :
    (∃ board : List Nat, board.Nodup ∧ required countRector ⊆ board ∧ board.length = n) ↔
      (if countRector then 9 else 8) ≤ n := by
  rw [WllLemmas.BoardSize.board_iff _ (conflict countRector).1]
  cases countRector <;> exact Iff.rfl
end Misri
#print axioms Misri.size_iff
