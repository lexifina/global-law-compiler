import Juris
open Juris
namespace Observe41
-- A test adapter; no theorem credit. Neither Boolean nor sign comparison supplied.
structure Reading (P : Prop) where
  bit : Bool
  sound : bit = true ↔ P

def read {b : Bool} {P : Prop} (proof : b = true ↔ P) : Reading P := ⟨b, proof⟩

theorem interpret {P : Prop} (r : Reading P) : (if r.bit then P else ¬ P) := by
  rcases r with ⟨b, e⟩
  cases b <;> simp [← e]
#print axioms interpret
#eval (read (duplicate_spec ([[49], [50], [51]] : List (List Nat)))).bit
#eval (read (duplicate_spec ([[49], [50], [50], [51]] : List (List Nat)))).bit
#eval (read (jump_spec [1, 2, 3])).bit
#eval (read (jump_spec [1, 2, 4])).bit
#eval (read (doubled_spec ([[88], [89], [88]] : List (List Nat)))).bit
#eval (read (doubled_spec ([[116, 104, 101], [116, 104, 101], [108, 97, 119]] : List (List Nat)))).bit
#eval (read (omission_spec ([[109, 97, 121], [110, 111, 116]] : List (List Nat)) [[109, 97, 121], [110, 111, 116]])).bit
#eval (read (omission_spec ([[115, 104, 97, 108, 108], [97, 112, 112, 108, 121]] : List (List Nat)) [[115, 104, 97, 108, 108], [110, 111, 116], [97, 112, 112, 108, 121]])).bit
#eval (read (balance_spec [(1),(1),(-1),(-1)])).bit
#eval (read (balance_spec [(1),(-1),(-1)])).bit
#eval (read (compare_spec ([65] : List Nat) [65])).bit
#eval (read (compare_spec ([108, 105, 115, 116] : List Nat) [102, 101, 101])).bit
#eval (read (absent_spec [(88)] ([[(88)],[(89)]] : List (List Nat)))).bit
#eval (read (absent_spec [(99)] ([[(97)],[(98)]] : List (List Nat)))).bit
#eval (read (compare_spec ([50] : List Nat) [51])).bit
#eval (read (absent_spec [(111),(108),(100)] ([[(110),(101),(119)]] : List (List Nat)))).bit
#eval (read (compare_spec ([49, 48] : List Nat) [49, 48])).bit
#eval (read (compare_spec ([51] : List Nat) [51, 48])).bit
#eval (read (calendar_spec 2000 2 29)).bit
#eval (read (calendar_spec 2025 2 29)).bit
#eval (read (weekday_spec (2026) (12) (16) (2) (by decide))).bit
#eval (read (weekday_spec (2026) (12) (16) (1) (by decide))).bit
#eval (read (year_spec [(49),(48),(48),(48)])).bit
#eval (read (year_spec [(50),(48),(50),(53),(54)])).bit
#eval (read (sum_spec (100) [(60),(40)])).bit
#eval (read (sum_spec (101) [(60),(40)])).bit
#eval (read (limit_spec (3) (4))).bit
#eval (read (limit_spec (20) (18))).bit
#eval (read (product_spec (100) (11) (10) (2) (121))).bit
#eval (read (product_spec (100) (11) (10) (2) (120))).bit
#eval (read (gap_verified (0,6) [(0,2), (3,6)])).bit
#eval (read (gap_verified (0,9) [(0,3), (5,9)])).bit
#eval (read (empty_spec [((0),(6)),((6),(9))])).bit
#eval (read (empty_spec [((0),(4)),((5),(8))])).bit
#eval (read (sat_spec [[(1,true)],[(1,false),(2,true)]])).bit
#eval (read (sat_spec [[(1,true)],[(1,false)]])).bit
#eval (read (diff_spec [((1),(2),(5)),((2),(1),(-5))])).bit
#eval (read (diff_spec [((0),(1),(-1)),((1),(0),(0))])).bit
#eval (read (limit_spec (5) (5))).bit
#eval (read (limit_spec (6) (5))).bit
#eval (read (absent_spec [(65)] ([[(66)],[(67)]] : List (List Nat)))).bit
#eval (read (out_spec (10) (5) (20))).bit
#eval (read (out_spec (23) (2) (22))).bit
#eval (read (absent_spec [(69),(67),(85)] ([[(69),(85),(82)]] : List (List Nat)))).bit
#eval (read (limit_spec (7) (7))).bit
#eval (read (limit_spec (8) (7))).bit
#eval (read (limit_spec (15) (12))).bit
#eval (read (reach_spec (2) (4) [((2),(3)),((3),(4))])).bit
#eval (read (reach_spec (1) (4) [((1),(2)),((2),(3))])).bit
#eval (read (compare_spec ([51, 48] : List Nat) [57, 48])).bit
#eval (read (compare_spec ([109, 117, 115, 116] : List Nat) [109, 117, 115, 116])).bit
#eval (read (compare_spec ([109, 117, 115, 116] : List Nat) [102, 111, 114, 98, 105, 100])).bit
#eval (read (limit_spec (48) (24))).bit
#eval (read (lists_spec ([[(66)],[(65)]] : List (List Nat)) ([[(65)],[(66)]] : List (List Nat)))).bit
#eval (read (lists_spec ([[(65)],[(66)]] : List (List Nat)) ([[(65)],[(67)]] : List (List Nat)))).bit
#eval (read (compare_spec ([52] : List Nat) [53])).bit
#eval (read (overlap_spec [((0),(3)),((4),(7))])).bit
#eval (read (overlap_spec [((0),(4)),((4),(8))])).bit
#eval (read (defeat_spec [((1),true),((2),false)])).bit
#eval (read (defeat_spec [((3),true),((3),false),((2),true)])).bit
#eval (read (cycle_spec [((0),(1)),((1),(2))])).bit
#eval (read (cycle_spec [((1),(2)),((2),(1))])).bit
#eval (read (fixed_spec [(1,.inr (2,true)),(2,.inl false),(3,.inr (1,true))])).bit
#eval (read (fixed_spec [(1,.inr (2,true)),(2,.inr (1,true))])).bit
#eval (read (absent_spec [(114),(101),(110),(116)] ([[(112),(97),(114),(107),(115)],[(114),(111),(97),(100),(115)]] : List (List Nat)))).bit
#eval (read (floor_spec (6) (6))).bit
#eval (read (floor_spec (9) (10))).bit
#eval (read (limit_spec (125) (100))).bit
#eval (read (limit_spec (30) (25))).bit
#eval (read (compare_spec ([51] : List Nat) [52])).bit
#eval (read (lists_spec ([[(115),(101),(108),(108),(101),(114)],[(109),(97),(107),(101),(114)]] : List (List Nat)) ([[(109),(97),(107),(101),(114)]] : List (List Nat)))).bit
#eval (read (omitted_spec ([[(65)],[(66)]] : List (List Nat)) ([[(65)]] : List (List Nat)))).bit
#eval (read (omitted_spec ([[(119),(111),(114),(107),(101),(114)]] : List (List Nat)) ([[(119),(111),(114),(107),(101),(114)],[(116),(114),(97),(105),(110),(101),(101)]] : List (List Nat)))).bit
#eval (read (compare_spec ([50, 48, 48, 48, 45, 48, 49, 45, 48, 49] : List Nat) [50, 48, 48, 48, 45, 48, 49, 45, 48, 49])).bit
#eval (read (compare_spec ([50, 48, 49, 48, 45, 48, 49, 45, 48, 50] : List Nat) [50, 48, 49, 48, 45, 48, 49, 45, 48, 51])).bit
#eval (read (floor_spec (14) (15))).bit
#eval (read (neither_spec (0) (1))).bit
#eval (read (neither_spec (0) (0))).bit
#eval (read (both_spec (1) (0))).bit
#eval (read (both_spec (1) (1))).bit
#eval (read (compare_spec ([49, 57, 55, 48, 45, 48, 53, 45, 48, 51] : List Nat) [49, 57, 55, 48, 45, 48, 53, 45, 48, 52])).bit
#eval (read (void_spec (1))).bit
#eval (read (void_spec (0))).bit
#eval (read (compare_spec ([50, 48, 49, 49, 45, 48, 49, 45, 48, 49] : List Nat) [50, 48, 49, 50, 45, 48, 49, 45, 48, 49])).bit
#eval (read (ages_spec 18 18)).bit
#eval (read (ages_spec 21 21)).bit
#eval (read (ages_spec 40 40)).bit
#eval (read (limit_spec (50000000) (50000000))).bit
#eval (read (limit_spec (5000000) (50000000))).bit
#eval (read (jump_spec [117, 118, 119, 120])).bit
#eval (read (duplicate_spec ([[49, 48, 50], [49, 48, 51], [49, 48, 52], [49, 48, 53]] : List (List Nat)))).bit
#eval (read (doubled_spec ([[114, 97, 116, 104, 101, 114], [116, 104, 97, 110], [116, 104, 101], [112, 111, 119, 101, 114], [116, 111], [114, 117, 108, 101]] : List (List Nat)))).bit
#eval (read (duplicate_spec ([[57, 52], [57, 53], [57, 54], [57, 55]] : List (List Nat)))).bit
#eval (read (jump_spec [94, 95, 96, 97])).bit
#eval (read (doubled_spec ([[107, 100, 121], [115, 101], [117, 106, 97, 108], [117, 106, 97, 108], [102, 117, 110, 107, 99, 101], [115, 111, 117, 100, 99, 101], [110, 101, 98, 111], [106, 105, 110, 233], [102, 117, 110, 107, 99, 101]] : List (List Nat)))).bit
#eval (read (omission_spec ([[102, 111, 114], [114, 101, 103, 117, 108, 97, 116, 105, 110, 103], [116, 104, 101], [112, 114, 97, 99, 116, 105, 99, 101], [97, 110, 100], [112, 114, 111, 99, 101, 101, 100, 105, 110, 103, 115], [111, 102], [115, 117, 99, 104]] : List (List Nat)) [[102, 111, 114], [114, 101, 103, 117, 108, 97, 116, 105, 110, 103], [116, 104, 101], [112, 114, 97, 99, 116, 105, 99, 101], [97, 110, 100], [112, 114, 111, 99, 101, 101, 100, 105, 110, 103, 115], [111, 102], [115, 117, 99, 104]])).bit
#eval (read (jump_spec [110, 112, 113])).bit
#eval (read (doubled_spec ([[1084, 1086, 1078, 1077], [1076, 1072], [1089, 1077], [1089, 1077], [1082, 1086, 1088, 1080, 1089, 1090, 1080], [1074, 1086], [1089, 1086, 1075, 1083, 1072, 1089, 1085, 1086, 1089, 1090], [1089, 1086]] : List (List Nat)))).bit
#eval (read (omission_spec ([[1084, 1086, 1078, 1077], [1076, 1072], [1089, 1077], [1082, 1086, 1088, 1080, 1089, 1090, 1080], [1074, 1086], [1089, 1086, 1075, 1083, 1072, 1089, 1085, 1086, 1089, 1090], [1089, 1086]] : List (List Nat)) [[1084, 1086, 1078, 1077], [1076, 1072], [1089, 1077], [1082, 1086, 1088, 1080, 1089, 1090, 1080], [1074, 1086], [1089, 1086, 1075, 1083, 1072, 1089, 1085, 1086, 1089, 1090], [1089, 1086]])).bit
#eval (read (omission_spec ([[1089, 1086, 1089, 1090, 1086, 1112, 1073, 1072], [1085, 1072, 1089, 1090, 1072, 1087, 1091, 1074, 1072], [1087, 1088, 1077, 1090, 1089, 1090, 1086, 1080], [1085, 1077, 1087, 1086, 1089, 1088, 1077, 1076, 1085, 1072], [1074, 1086, 1077, 1085, 1072], [1086, 1087, 1072, 1089, 1085, 1086, 1089, 1090], [1086, 1076]] : List (List Nat)) [[1089, 1086, 1089, 1090, 1086, 1112, 1073, 1072], [1085, 1072, 1089, 1090, 1072, 1087, 1091, 1074, 1072], [1082, 1086, 1075, 1072], [1087, 1088, 1077, 1090, 1089, 1090, 1086, 1080], [1085, 1077, 1087, 1086, 1089, 1088, 1077, 1076, 1085, 1072], [1074, 1086, 1077, 1085, 1072], [1086, 1087, 1072, 1089, 1085, 1086, 1089, 1090], [1086, 1076]])).bit
#eval (read (jump_spec [108, 109, 110, 111])).bit
#eval (read (jump_spec [75, 77, 78])).bit
#eval (read (doubled_spec ([[100, 101], [112, 101, 114, 99, 101, 118, 111, 105, 114], [108, 101, 115], [105, 109, 112, 244, 116, 115], [101, 116], [111, 117, 118, 114, 101], [112, 97, 114], [100, 233, 99, 114, 101, 116]] : List (List Nat)))).bit
#eval (read (doubled_spec ([[108, 101], [97, 100, 117, 99, 101], [110, 101, 238, 110, 116, 226, 114, 122, 105, 97, 116], [110, 101, 238, 110, 116, 226, 114, 122, 105, 97, 116], [108, 97], [99, 117, 110, 111, 537, 116, 105, 110, 539, 97]] : List (List Nat)))).bit
#eval (read (omission_spec ([[100, 101], [112, 101, 114, 99, 101, 118, 111, 105, 114], [108, 101, 115], [105, 109, 112, 244, 116, 115], [101, 116], [111, 117, 118, 114, 101], [112, 97, 114], [100, 233, 99, 114, 101, 116]] : List (List Nat)) [[100, 101], [112, 101, 114, 99, 101, 118, 111, 105, 114], [108, 101, 115], [105, 109, 112, 244, 116, 115], [101, 116], [111, 117, 118, 114, 101], [112, 97, 114], [100, 233, 99, 114, 101, 116]])).bit
#eval (read (compare_spec ([50] : List Nat) [50])).bit
#eval (read (compare_spec ([57, 55] : List Nat) [51, 55])).bit
#eval (read (calendar_spec 1987 12 31)).bit
#eval (read (compare_spec ([57, 57] : List Nat) [56, 57])).bit
#eval (read (compare_spec ([50, 53] : List Nat) [57, 53])).bit
#eval (read (compare_spec ([49, 49] : List Nat) [49, 49])).bit
#eval (read (compare_spec ([49, 49] : List Nat) [57, 49])).bit
#eval (read (compare_spec ([50, 53] : List Nat) [50, 53])).bit
#eval (read (compare_spec ([57, 48] : List Nat) [56, 48])).bit
#eval (read (compare_spec ([54, 50] : List Nat) [54, 50])).bit
#eval (read (compare_spec ([54, 50] : List Nat) [57, 50])).bit
#eval (read (compare_spec ([53, 48] : List Nat) [57, 48])).bit
#eval (read (compare_spec ([49, 54] : List Nat) [49, 54])).bit
#eval (read (compare_spec ([56, 56] : List Nat) [57, 56])).bit
#eval (read (calendar_spec 2008 7 23)).bit
#eval (read (calendar_spec 2008 7 39)).bit
#eval (read (calendar_spec 1972 8 39)).bit
#eval (read (calendar_spec 2013 11 28)).bit
#eval (read (calendar_spec 2025 6 16)).bit
#eval (read (compare_spec ([51, 51] : List Nat) [51, 51])).bit
#eval (read (calendar_spec 1991 9 8)).bit
#eval (read (compare_spec ([55, 48] : List Nat) [55, 48])).bit
#eval (read (compare_spec ([57, 48] : List Nat) [55, 48])).bit
#eval (read (calendar_spec 1996 6 39)).bit
#eval (read (gap_verified (80001,300000) [(80001,120000), (120001,160000), (160001,300000)])).bit
#eval (read (gap_verified (80001,300000) [(80001,120000), (160001,300000)])).bit
#eval (read (gap_verified (300001,750000) [(300001,450000), (600001,750000)])).bit
#eval (read (gap_verified (750001,1200000) [(750001,900000), (900001,1050000), (1050001,1200000)])).bit
#eval (read (gap_verified (1200001,1800000) [(1200001,1350000), (1350000,1500000), (1500001,1800000)])).bit
#eval (read (gap_verified (1200001,1800000) [(1200001,1350000), (1500001,1800000)])).bit
#eval (read (gap_verified (1800001,4000000) [(1800001,2400000), (2400001,3000000), (3000001,4000000)])).bit
#eval (read (gap_verified (4000001,7000000) [(4000001,5000000), (5000001,6000000), (6000001,7000000)])).bit
#eval (read (omission_spec ([[121], [100, 101], [116, 117, 116, 111, 114], [115, 105, 110, 111], [101, 110], [101, 108]] : List (List Nat)) [[121], [100, 101], [116, 117, 116, 111, 114], [115, 105, 110, 111], [101, 110], [101, 108]])).bit
#eval (read (omission_spec ([[101, 102, 101, 99, 116, 105, 118, 97], [100, 101, 108], [100, 101], [101, 115, 116, 97, 98, 105, 108, 105, 100, 97, 100], [101, 110], [115, 117, 115], [110, 111, 114, 109, 97, 115]] : List (List Nat)) [[101, 102, 101, 99, 116, 105, 118, 97], [100, 101, 108], [112, 114, 105, 110, 99, 105, 112, 105, 111], [100, 101], [101, 115, 116, 97, 98, 105, 108, 105, 100, 97, 100], [101, 110], [115, 117, 115], [110, 111, 114, 109, 97, 115]])).bit
#eval (read (doubled_spec ([[101, 99, 111, 110, 243, 109, 105, 99, 111, 115], [121], [115, 111, 99, 105, 97, 108, 101, 115], [115, 111, 99, 105, 97, 108, 101, 115], [113, 117, 101], [108, 101, 115], [115, 111, 110]] : List (List Nat)))).bit
#eval (read (doubled_spec ([[1086, 1090], [1079, 1072, 1082, 1086, 1085, 1072], [1090, 1072, 1081, 1085, 1072], [1090, 1072, 1081, 1085, 1072], [1080, 1083, 1080], [1085, 1077], [1079, 1072, 1089, 1103, 1075, 1072], [1095, 1091, 1078, 1076, 1080]] : List (List Nat)))).bit
#eval (read (duplicate_spec ([[49, 49, 53], [49, 49, 54], [49, 49, 54], [49, 49, 56]] : List (List Nat)))).bit
#eval (read (jump_spec [115, 116, 117, 118])).bit
#eval (read (jump_spec [115, 117, 118])).bit
#eval (read (jump_spec [110, 111, 112, 113])).bit
#eval (read (duplicate_spec ([[52, 56], [52, 57], [53, 48], [53, 49]] : List (List Nat)))).bit
#eval (read (omission_spec ([[1380, 1377, 1407, 1377, 1406, 1400, 1408, 1387], [1398, 1391, 1377, 1407, 1396, 1377, 1396, 1378], [1392, 1381, 1407, 1377, 1402, 1398, 1380, 1400, 1410, 1396], [1392, 1377, 1408, 1400, 1410, 1409, 1381, 1388, 1400, 1410], [1391, 1377, 1396], [1398, 1408, 1377, 1398], [1377, 1382, 1377, 1407, 1400, 1410, 1385, 1397, 1400, 1410, 1398, 1387, 1409]] : List (List Nat)) [[1380, 1377, 1407, 1377, 1406, 1400, 1408, 1387], [1398, 1391, 1377, 1407, 1396, 1377, 1396, 1378], [1412, 1408, 1381, 1377, 1391, 1377, 1398], [1392, 1381, 1407, 1377, 1402, 1398, 1380, 1400, 1410, 1396], [1392, 1377, 1408, 1400, 1410, 1409, 1381, 1388, 1400, 1410], [1391, 1377, 1396], [1398, 1408, 1377, 1398], [1377, 1382, 1377, 1407, 1400, 1410, 1385, 1397, 1400, 1410, 1398, 1387, 1409]])).bit
#eval (read (doubled_spec ([[112, 114, 111, 115, 101, 99, 117, 116, 105, 111, 110], [111, 114], [112, 117, 110, 105, 115, 104, 109, 101, 110, 116], [111, 102], [97, 110, 121]] : List (List Nat)))).bit
#eval (read (duplicate_spec ([[57, 55], [57, 56], [57, 56], [49, 48, 48]] : List (List Nat)))).bit
#eval (read (omission_spec ([[114, 101, 99, 101, 105, 116, 97, 115], [100, 101], [97, 111, 115], [100, 101, 109, 97, 105, 115]] : List (List Nat)) [[114, 101, 99, 101, 105, 116, 97, 115], [100, 101], [99, 111, 110, 116, 114, 105, 98, 117, 105, 231, 227, 111], [97, 111, 115], [100, 101, 109, 97, 105, 115]])).bit
#eval (read (duplicate_spec ([[57, 49], [57, 50], [57, 51], [57, 52]] : List (List Nat)))).bit
#eval (read (duplicate_spec ([[57, 49], [57, 50], [57, 50], [57, 52]] : List (List Nat)))).bit
#eval (read (duplicate_spec ([[55, 52], [55, 53], [55, 53], [55, 55]] : List (List Nat)))).bit
end Observe41
