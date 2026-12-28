-- proof-id: pf-7c41e09b52d6
import QuestionRows
import DateFaults
import Deadlines.Proof
/-!
# The one-pair and one-list solver questions, as instances

Every recorded answer of the `detect` rows and of the `single` rows in `proofs/z3/questions`, looked up from the general
tests of `QuestionRows` (what each test means for every pair and list is proved there), of `DateFaults` and of
`Deadlines` (periods that cannot all be kept, exactly when some of them close a circle: `Deadlines.exact`). Words are
written as numbers, equal words as equal numbers. Written by a script from the rows. Not here: four `sat` and four
`fixed` rows, each one formula with no family around it. These are tests of the checks, not statements about a law.
-/
open QuestionRows

/-- The periods cannot all be kept. -/
def clashes (c : List Deadlines.Con) : Bool := match Deadlines.check c with | .clash _ => true | .schedule _ => false
theorem clashes_iff (c : List Deadlines.Con) : clashes c = true ↔ ¬ Deadlines.Feasible c := by
  rw [Deadlines.decides c, clashes]
  cases h : Deadlines.check c <;> simp

def rowsDate : List (Nat × Nat × Nat × Bool) := [
  (1972, 8, 39, true), (2400, 2, 29, false), (1996, 6, 39, true), (2008, 7, 23, false), (1991, 9, 8, false), (1900, 2, 29, true), (1987, 12, 31, false),
  (2025, 6, 16, false), (2008, 7, 39, true), (2013, 11, 28, false), (2000, 2, 29, false), (2025, 2, 29, true)]
example : rowsDate.all (fun (y, m, d, a) => (!decide (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m)) == a) = true := by decide +kernel

def rowsWeekday : List (Nat × Nat × Nat × Nat × Bool) := [
  (2000, 1, 1, 4, true), (2000, 1, 1, 5, false), (2026, 12, 16, 2, false), (2026, 12, 16, 1, true)]
example : rowsWeekday.all (fun (y, m, d, w, a) => (!Nat.beq (DateFaults.dayName y m d) w) == a) = true := by decide +kernel

def rowsCycle : List (List Deadlines.Con × Bool) := [
  ([⟨0, 1, -1, false⟩, ⟨2, 0, -1, false⟩, ⟨2, 3, -1, false⟩, ⟨4, 3, -1, false⟩, ⟨5, 4, -1, false⟩, ⟨5, 2, -1, false⟩], false),
  ([⟨0, 1, -1, false⟩, ⟨2, 0, -1, false⟩, ⟨2, 3, -1, false⟩, ⟨4, 3, -1, false⟩, ⟨5, 4, -1, false⟩, ⟨3, 2, -1, false⟩], true),
  ([⟨6, 7, -1, false⟩, ⟨8, 6, -1, false⟩], false), ([⟨8, 6, -1, false⟩, ⟨6, 8, -1, false⟩], true)]
example : rowsCycle.all (fun (c, a) => clashes c == a) = true := by decide +kernel

def rowsAbsent : List (List Nat × List Nat × Bool) := [
  ([9], [10, 11, 9, 12, 13], false), ([14], [15, 16, 17, 18, 19], true), ([20], [21, 22, 20, 23, 24, 25], false), ([9], [10, 11, 26, 12, 13], true),
  ([27], [28, 29, 30, 31, 32], true), ([20], [21, 22, 33, 23, 24, 25], true), ([14], [15, 16, 14, 18, 19], false), ([34], [35, 36, 34, 37, 38], false),
  ([27], [28, 29, 27, 31, 32], false), ([34], [35, 36, 39, 37, 38], true), ([40], [40, 41], false), ([42], [43, 44], true), ([40], [40, 41], false),
  ([45], [46], true), ([40], [40, 41], false), ([47], [48, 49], true), ([40], [40, 41], false), ([50], [51], true), ([40], [40, 41], false),
  ([9], [11, 52], true)]
example : rowsAbsent.all (fun (l, m, a) => absent l m == a) = true := by decide +kernel

def rowsEmpty : List (List Range × Bool) := [
  ([(0, 6), (6, 9)], false), ([(19, 30), (17, 24), (25, 70), (23, 25)], true), ([(19, 30), (17, 24), (24, 70), (23, 25)], false), ([(0, 4), (5, 8)], true)]
example : rowsEmpty.all (fun (rs, a) => clash rs == a) = true := by decide +kernel

def pairsSame : List (Int × Int × Bool) := [
  (0, 1, false), (0, 2, false), (0, 3, false), (0, 4, false), (0, 5, false), (0, 6, false), (0, 7, false), (1, 0, false), (1, 2, false), (1, 3, false),
  (1, 6, false), (2, 0, false), (2, 1, false), (2, 3, false), (2, 29, false), (3, 0, false), (3, 1, false), (3, 2, false), (3, 4, false), (3, 8, false),
  (4, 0, false), (4, 2, false), (4, 3, false), (4, 4, true), (4, 5, false), (5, 2, false), (5, 4, false), (5, 6, false), (5, 7, false), (5, 8, false),
  (5, 58, false), (6, 0, false), (6, 8, false), (7, 18, false), (8, 3, false), (10, 19, false), (13, 30, false), (14, 40, false), (19, 90, false),
  (20, 90, false), (26, 24, false), (30, 20, false), (30, 60, false), (30, 80, false), (33, 35, false), (36, 6, false), (50, 60, false), (60, 90, false),
  (60, 4400, false), (81, 180, false), (100, 5, false), (161, 160, false), (164, 81, false), (1000, 12103051258, false), (1001, 1600001, false),
  (1010, 10000, false), (1500, 12500, false), (1664, 2664, false), (12705, 12706, false), (25000, 5000, false), (175000, 174000, false),
  (700000, 750000, false), (2000500, 2500000, false), (5000000, 500000, false), (14000170, 14170000, false), (8997347000, 8992347000, false), (0, 1, false),
  (0, 2, false), (0, 3, false), (0, 4, false), (0, 5, false), (0, 6, false), (0, 59, false), (1, 0, false), (1, 2, false), (1, 3, false), (1, 10, false),
  (1, 19, false), (2, 0, false), (2, 1, false), (2, 3, false), (2, 4, false), (2, 5, false), (2, 9, false), (2, 28, false), (3, 1, false), (3, 2, false),
  (3, 4, false), (3, 5, false), (4, 0, false), (4, 1, false), (4, 2, false), (4, 3, false), (4, 14, false), (5, 4, false), (5, 6, false), (5, 8, false),
  (6, 5, false), (6, 8, false), (10, 1, false), (10, 14, false), (11, 1, false), (12, 10, false), (13, 30, false), (16, 60, false), (19, 13, false),
  (20, 25, false), (27, 26, false), (30, 3, false), (30, 80, false), (30, 1984, false), (35, 34, false), (50, 45, false), (74, 1984, false), (81, 82, false),
  (101, 100, false), (150, 250, false), (220, 264, false), (300, 17, false), (1000, 9318412184, false), (1010, 10000, false), (135000, 35000, false),
  (932000, 1931, false), (939000, 372567, false), (1001000, 1000000000, false), (14000170, 14170000, false)]
example : pairsSame.all (fun (x, y, a) => same x y == a) = true := by decide +kernel

def pairsUnique : List (Int × Int × Bool) := [
  (1, 1, false), (1, 2, true), (1, 3, true), (2, 1, true), (2, 2, false), (2, 3, true), (2, 4, true), (2, 6, true), (2, 16, true), (3, 1, true), (3, 2, true),
  (3, 3, false), (3, 4, true), (3, 5, true), (3, 13, true), (4, 1, true), (4, 2, true), (4, 4, false), (4, 5, true), (5, 1, true), (5, 5, false), (5, 6, true),
  (5, 7, true), (5, 23, true), (6, 1, true), (6, 6, false), (6, 7, true), (7, 7, false), (7, 8, true), (8, 8, false), (8, 9, true), (11, 11, false),
  (11, 12, true), (12, 12, false), (12, 13, true), (14, 1, true), (14, 14, false), (19, 19, false), (19, 20, true), (20, 20, false), (20, 21, true),
  (27, 27, false), (1, 1, false), (1, 2, true), (1, 3, true), (2, 1, true), (2, 2, false), (2, 3, true), (2, 4, true), (2, 6, true), (2, 9, true),
  (3, 1, true), (3, 2, true), (3, 3, false), (3, 4, true), (4, 1, true), (4, 4, false), (4, 5, true), (5, 2, true), (5, 5, false), (5, 6, true), (5, 7, true),
  (6, 6, false), (6, 7, true), (6, 8, true), (7, 7, false), (7, 8, true), (7, 9, true), (8, 8, false), (9, 9, false), (9, 10, true), (14, 14, false),
  (14, 15, true), (17, 17, false), (17, 18, true), (17, 19, true), (112, 112, false), (112, 113, true)]
example : pairsUnique.all (fun (x, y, a) => (!same x y) == a) = true := by decide +kernel

def rowsRepeat : List (List Nat × Bool) := [
  ([53, 54, 55, 56, 57, 58, 59, 60], false), ([61, 62, 63, 63, 64, 65, 66, 67], true), ([200, 201, 173, 43, 202, 181, 203], false),
  ([204, 205, 206, 172, 207], false), ([208, 209, 210, 210, 211, 212], true), ([189, 190, 191, 191, 192, 193, 194, 195], true),
  ([213, 185, 214, 214, 215, 55, 216], true), ([217, 218, 168, 219, 220, 221], false), ([222, 223, 224, 224, 225, 226, 227, 228, 225], true),
  ([40, 41, 40], false), ([200, 201, 173, 43, 43, 202, 181, 203], true), ([168, 168, 229], true)]
example : rowsRepeat.all (fun (l, a) => repeated l == a) = true := by decide +kernel

def pairsFuture : List (Int × Int × Bool) := [
  (730758, 739966, false), (733711, 739966, false), (733831, 739966, false), (738520, 739966, false), (727198, 739966, false), (730928, 739966, false),
  (733711, 739966, false), (733831, 739966, false), (736145, 739966, false), (738520, 739966, false)]
example : pairsFuture.all (fun (x, y, a) => future x y == a) = true := by decide +kernel

def rowsBalance : List (List Bool × Bool) := [
  ([true, true, false, true, true, false, false, false, true, false, true, false], false),
  ([true, true, false, true, true, false, false, false, false, true, true, false], true), ([true, true, false, false], false), ([true, false, false], true)]
example : rowsBalance.all (fun (l, a) => (!closes 0 l) == a) = true := by decide +kernel

def rowsBoth : List (Int × Int × Int × Bool) := [
  (1, 1, 1, true), (0, 1, 1, false), (1, 0, 1, false), (1, 1, 1, true)]
example : rowsBoth.all (fun (x, y, v, a) => (same x v && same y v) == a) = true := by decide +kernel

def rowsCapacity : List (Int × Int × Bool) := [
  (141, 141, false), (141, 140, true), (5, 5, false), (6, 5, true)]
example : rowsCapacity.all (fun (x, y, a) => decide (y < x) == a) = true := by decide +kernel

def rowsClash : List (Nat × Nat × Bool) := [
  (68, 68, false), (69, 68, true), (68, 69, true), (69, 69, false), (69, 69, false), (69, 68, true), (69, 69, false), (69, 68, true)]
example : rowsClash.all (fun (x, y, a) => (!same x y) == a) = true := by decide +kernel

def rowsDefeat : List (List Range × Bool) := [
  ([(6, (-1)), (9, 1), (6, 1), (7, 1), (8, (-1))], false), ([(6, (-1)), (9, 1), (6, 1), (7, 1), (9, (-1))], true), ([(1, 1), (2, (-1))], false),
  ([(3, 1), (3, (-1)), (2, 1)], true)]
example : rowsDefeat.all (fun (rs, a) => tie rs == a) = true := by decide +kernel

def rowsDiff : List (List Deadlines.Con × Bool) := [
  ([⟨6, 70, 6, false⟩, ⟨70, 8, -8, false⟩, ⟨8, 71, 3, false⟩, ⟨71, 6, -2, false⟩, ⟨6, 8, 9, false⟩], true),
  ([⟨6, 70, 6, false⟩, ⟨70, 8, -8, false⟩, ⟨8, 71, 3, false⟩, ⟨71, 6, -1, false⟩, ⟨6, 8, 9, false⟩], false), ([⟨8, 6, 5, false⟩, ⟨6, 8, -5, false⟩], false),
  ([⟨6, 7, -1, false⟩, ⟨7, 6, 0, false⟩], true)]
example : rowsDiff.all (fun (c, a) => clashes c == a) = true := by decide +kernel

def rowsDup : List (List Nat × Bool) := [
  ([72, 73, 73, 74], true), ([75, 76, 77, 72], false), ([78, 79, 80, 81, 82, 83, 84, 85], false), ([86, 87, 87, 88], true), ([89, 90, 91, 92], false),
  ([93, 94, 95, 75], false), ([78, 79, 80, 81, 82, 83, 80, 85], true), ([96, 97, 98, 99], false), ([100, 101, 101, 102], true), ([93, 94, 94, 75], true),
  ([6, 8, 103], false), ([6, 8, 8, 103], true)]
example : rowsDup.all (fun (l, a) => dup l == a) = true := by decide +kernel

def rowsFloor : List (Int × Int × Bool) := [
  (16, 16, false), (2581, 2580, true), (17, 16, true), (2580, 2580, false), (6, 6, false), (10, 9, true), (6, 6, false), (15, 14, true)]
example : rowsFloor.all (fun (x, y, a) => decide (y < x) == a) = true := by decide +kernel

def rowsGt : List (Int × Int × Bool) := [
  (725493, 725493, false), (725493, 725492, true), (721478, 721478, false), (721478, 721477, true), (618, 618, false), (618, 617, true), (3, 4, false),
  (20, 18, true), (7, 7, false), (8, 7, true), (7, 7, false), (15, 12, true)]
example : rowsGt.all (fun (x, y, a) => decide (y < x) == a) = true := by decide +kernel

def rowsLength : List (Nat × Bool) := [
  (5, true), (4, false), (4, false), (5, true)]
example : rowsLength.all (fun (x, a) => (!same x 4) == a) = true := by decide +kernel

def rowsNe : List (Nat × Nat × Bool) := [
  (72, 84, true), (104, 104, false), (105, 105, false), (106, 107, true), (108, 109, true), (110, 111, true), (112, 112, false), (113, 113, false),
  (114, 114, false), (115, 115, false), (114, 116, true), (2, 2, false), (117, 76, true), (118, 73, true), (8, 8, false), (119, 120, true), (2, 93, true),
  (121, 122, true), (123, 123, false), (105, 124, true), (115, 125, true), (121, 126, true), (117, 117, false), (123, 127, true), (128, 128, false),
  (126, 126, false), (119, 119, false), (129, 94, true), (129, 129, false), (112, 130, true), (110, 110, false), (113, 131, true), (98, 121, true),
  (106, 106, false), (47, 47, false), (132, 133, true), (47, 47, false), (8, 103, true), (1, 1, false), (103, 134, true), (47, 47, false), (134, 121, true),
  (47, 47, false), (135, 70, true), (47, 47, false), (103, 135, true), (136, 136, false), (137, 138, true), (136, 136, false), (139, 140, true),
  (136, 136, false), (141, 142, true)]
example : rowsNe.all (fun (x, y, a) => (!same x y) == a) = true := by decide +kernel

def rowsNeither : List (Int × Int × Int × Bool) := [
  (0, 1, 0, false), (0, 0, 0, true), (0, 1, 0, false), (0, 0, 0, true)]
example : rowsNeither.all (fun (x, y, v, a) => (same x v && same y v) == a) = true := by decide +kernel

def rowsOmit : List (List Nat × List Nat × Bool) := [
  ([143, 144, 145, 146, 147, 148, 149], [143, 144, 150, 145, 146, 147, 148, 149], true),
  ([53, 54, 55, 56, 57, 58, 59, 60], [53, 54, 55, 56, 57, 58, 59, 60], false),
  ([151, 152, 153, 154, 155, 156, 157], [151, 152, 158, 153, 154, 155, 156, 157], true),
  ([159, 160, 53, 161, 162, 163, 164], [159, 160, 165, 53, 161, 162, 163, 164], true),
  ([166, 167, 168, 169, 170, 171, 172, 173], [166, 167, 168, 169, 170, 171, 172, 173], false), ([174, 53, 175, 176], [174, 53, 177, 175, 176], true),
  ([178, 43, 179, 180, 181, 182], [178, 43, 179, 180, 183, 184, 182], false), ([178, 43, 179, 180, 181, 182], [178, 43, 179, 180, 181, 184, 182], true),
  ([185, 53, 186, 187, 162, 188], [185, 53, 186, 187, 162, 188], false), ([189, 190, 191, 192, 193, 194, 195], [189, 190, 191, 192, 193, 194, 195], false),
  ([196, 197], [196, 197], false), ([198, 199], [198, 197, 199], true)]
example : rowsOmit.all (fun (l, m, a) => omits l m == a) = true := by decide +kernel

def rowsOutside : List (Int × Int × Int × Bool) := [
  (715881, 715881, 722437, false), (715880, 715881, 722437, true), (10, 5, 20, false), (23, 2, 22, true)]
example : rowsOutside.all (fun (x, l, h, a) => (!decide (has (l, h) x)) == a) = true := by decide +kernel

def rowsProduct : List (Nat × Nat × Nat × Nat × Nat × Bool) := [
  (1000000, 101, 100, 3, 1030300, true), (1000000, 101, 100, 3, 1030301, false), (100, 11, 10, 2, 121, false), (100, 11, 10, 2, 120, true)]
example : rowsProduct.all (fun (p, i, j, k, t, a) => (!Nat.beq (p * i ^ k) (t * j ^ k)) == a) = true := by decide +kernel

-- reach
example : ¬ Reaches [(3, 1), (4, 2), (1, 8), (1, 2), (8, 5), (5, 2)] 3 4 := closed_sound _ _ _ [3, 1, 8, 2, 5] (by decide)
example : Reaches [(3, 1), (4, 2), (1, 8), (1, 2), (8, 4), (5, 2)] 3 4 := path_sound _ _ [1, 8, 4] _ _ .refl (by decide)
example : Reaches [(2, 3), (3, 4)] 2 4 := path_sound _ _ [3, 4] _ _ .refl (by decide)
example : ¬ Reaches [(1, 2), (2, 3)] 1 4 := closed_sound _ _ _ [1, 2, 3] (by decide)

def rowsShort : List (Int × Bool) := [
  (0, true), (2, false), (1, false), (0, true)]
example : rowsShort.all (fun (x, a) => same x 0 == a) = true := by decide +kernel

def rowsSkip : List (List Int × Bool) := [
  ([110, 112, 113], true), ([115, 117, 118], true), ([110, 111, 112, 113], false), ([75, 76, 77, 77, 78, 80, 80, 81], true), ([108, 109, 110, 111], false),
  ([115, 116, 117, 118], false), ([94, 95, 96, 97], false), ([117, 118, 119, 120], false), ([75, 77, 78], true), ([75, 76, 77, 77, 78, 79, 80, 81], false),
  ([1, 2, 3], false), ([1, 2, 4], true)]
example : rowsSkip.all (fun (l, a) => skips l == a) = true := by decide +kernel

def rowsSubset : List (List Nat × List Nat × Bool) := [
  ([230, 231, 232], [232, 230, 231, 233], false), ([230, 231, 234], [232, 230, 231, 233], true), ([47], [47, 48], false), ([235, 230], [235], true)]
example : rowsSubset.all (fun (l, m, a) => absent l m == a) = true := by decide +kernel

def rowsSets : List (List Nat × List Nat × Bool) := [
  ([236], [236], false), ([237], [237], false), ([237], [237], false), ([238, 239, 240], [239, 240, 241], true),
  ([242, 243, 244, 245], [243, 244, 245, 242], false), ([246], [246], false), ([246], [246], false), ([238, 239, 240], [239, 240, 238], false),
  ([242, 243, 244, 245], [243, 244, 245, 247], true), ([48, 47], [47, 48], false), ([47, 48], [47, 49], true), ([48, 47], [47, 48], false),
  ([240, 248], [248], true)]
example : rowsSets.all (fun (l, m, a) => differ l m == a) = true := by decide +kernel

def rowsSum : List (Int × List Int × Bool) := [
  (610003, [1250, 597503, 11250], false), (610004, [1250, 597503, 11250], true), (100, [60, 40], false), (101, [60, 40], true)]
example : rowsSum.all (fun (t, l, a) => (!same l.sum t) == a) = true := by decide +kernel

def pairsBounded : List (Int × Int × Bool) := [
  (2, 1, false), (2, 2, true), (2, 3, true), (2, 6, true), (2, 7, true), (3, 1, false), (3, 2, false), (3, 3, true), (4, 1, false), (4, 2, false),
  (4, 3, false), (4, 4, true), (5, 3, false), (5, 4, false), (5, 5, true), (6, 1, false), (6, 5, false), (7, 5, false), (8, 1, false), (8, 7, false),
  (9, 3, false), (9, 6, false), (9, 8, false), (10, 3, false), (11, 4, false), (12, 1, false), (12, 5, false), (29, 28, false), (30, 28, false),
  (31, 28, false), (31, 29, false), (31, 30, false), (43, 42, false), (2, 1, false), (2, 2, true), (2, 4, true), (3, 1, false), (3, 2, false), (3, 3, true),
  (4, 2, false), (4, 3, false), (4, 4, true), (5, 3, false), (5, 4, false), (6, 5, false), (7, 1, false), (8, 1, false), (8, 7, false), (14, 10, false),
  (29, 28, false), (30, 28, false), (30, 29, false), (31, 28, false), (31, 30, false), (32, 9, false)]
example : pairsBounded.all (fun (x, y, a) => bounded x y == a) = true := by decide +kernel

def rowsGap : List (Int × Int × List Range × Bool) := [
  (300001, 750000, [(300001, 450000), (600001, 750000)], true), (1200001, 1800000, [(1200001, 1350000), (1350000, 1500000), (1500001, 1800000)], false),
  ((-5), 242, [((-4), 33), (77, 242), ((-5), (-5)), (34, 75)], true), (4000001, 7000000, [(4000001, 5000000), (5000001, 6000000), (6000001, 7000000)], false),
  (1200001, 1800000, [(1200001, 1350000), (1500001, 1800000)], true), (1800001, 4000000, [(1800001, 2400000), (2400001, 3000000), (3000001, 4000000)], false),
  (80001, 300000, [(80001, 120000), (120001, 160000), (160001, 300000)], false), (80001, 300000, [(80001, 120000), (160001, 300000)], true),
  (750001, 1200000, [(750001, 900000), (900001, 1050000), (1050001, 1200000)], false), ((-5), 242, [((-4), 33), (77, 242), ((-5), (-5)), (34, 76)], false),
  (0, 6, [(0, 2), (3, 6)], false), (0, 9, [(0, 3), (5, 9)], true)]
example : rowsGap.all (fun (l, h, rs, a) => gap l h rs == a) = true := by decide +kernel

def rowsLimit : List (Int × Int × Bool) := [
  (129900, 129899, true), (50000000, 50000000, false), (50000000, 50000000, false), (810, 809, true), (50000000, 50000000, false), (36, 36, false),
  (5000000, 50000000, false), (50000000, 50000000, false), (129900, 129900, false), (810, 810, false), (50000000, 50000000, false), (36, 35, true),
  (5, 5, false), (48, 24, true), (5, 5, false), (125, 100, true), (5, 5, false), (30, 25, true)]
example : rowsLimit.all (fun (x, y, a) => decide (y < x) == a) = true := by decide +kernel

def rowsOverlap : List (List Range × Bool) := [
  ([(19, 30), ((-3), 5), (6, 18), (31, 39)], false), ([(19, 30), ((-3), 5), (6, 19), (31, 39)], true), ([(0, 3), (4, 7)], false), ([(0, 4), (4, 8)], true)]
example : rowsOverlap.all (fun (rs, a) => overlap rs == a) = true := by decide +kernel

-- The seven formulas of the 1,009 `circle` rows, each at both of its cases, and whether the row says the answer is settled (`settled_iff`).
def circles : List (List Step × Bool) := [
  ([.no, .copy], true), ([.yes, .copy], true), ([.copy, .copy], false), ([.turn, .copy], false), ([.no], true), ([.copy], false), ([.yes], true), ([.copy, .no], true), ([.copy, .yes], true)]
example : circles.all (fun (c, a) => anchored c == a) = true := by decide

-- Control: one answer turned round is refused.
example : (pairsSame.map fun (x, y, a) => (x, y, !a)).any (fun (x, y, a) => same x y == a) = false := by decide +kernel
