-- proof-id: pf-93f48813997d
import WllLemmas.Sums
/-!
RDLN-J case JP01 (count vs list). Japan, 航空法施行規則 (昭和二十七年運輸省令第五十六号) 第百十三条.
Held: jp_git tree t:d1f84f61f6ed4d8a8f3fe404d098195a773aa312f413d4ea2e8c747d43020905,
key leg:jp/url:laws.e-gov.go.jp/law/327M50000800056#c~f:art:113/provision:_1 (points _1.._3),
file corpora/japan-law ministerial-ordinance/transport/1952/056/art-113.md @ b4469f0c4b0a,
held span sha256 6df112f3fbc1929486fdb7405f817f1347d1603460cbb87206fa1762c2907b02.
Official: https://laws.e-gov.go.jp/law/327M50000800056 (API v1 article 113, 19 Dec 2026: same sentence, three Item elements).
-/
namespace RDLNJ.JP01
open WllLemmas.Sums
/-- 「第四条第一号の航空灯台の種類は、左の四種とする。」 (四 = 4) -/
def stated : Nat := 4
/-- The points listed under that paragraph in the tree (一, 二, 三), quoted from the held text. -/
def listed : List String :=
  ["航空路灯台（航行中の航空機に航空路上の一点を示すために設置する灯火）",
   "地標航空灯台（航行中の航空機に特定の一点を示すために設置する灯火）",
   "危険航空灯台（航行中の航空機に特に危険を及ぼすおそれのある区域を示すために設置する灯火）"]
/-- The stated number of kinds differs from the number of kinds listed. -/
theorem count_vs_list : listed.length ≠ stated := count_ne_length stated listed (by decide)
/-- Exact: a stated number agrees with the list iff it is three. -/
theorem stated_iff (n : Nat) : listed.length = n ↔ n = 3 := eq_comm
/-- Control: with one more kind listed the stated four is right. -/
theorem fourth_control (kind : String) : (listed ++ [kind]).length = stated := rfl
end RDLNJ.JP01
#print axioms RDLNJ.JP01.count_vs_list
#print axioms RDLNJ.JP01.stated_iff
#print axioms RDLNJ.JP01.fourth_control
