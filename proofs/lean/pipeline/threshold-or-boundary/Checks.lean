-- proof-id: pf-ccb8af089c82
import Juris.Literal
import Juris.Reading
import Juris.Intervals
namespace Juris

def balanced (n : Int) : List Int → Bool
  | [] => decide (n = 0)
  | x::xs => decide (0 ≤ n) && balanced (n+x) xs

theorem prefixes_ok (xs : List Int) (n : Int) : balanced n xs = true ↔
    n + xs.sum = 0 ∧ ∀ l r, xs = l ++ r → 0 ≤ n + l.sum := by
  induction xs generalizing n with
  | nil => simp [balanced]; omega
  | cons a xs ih =>
    simp only [balanced, Bool.and_eq_true,decide_eq_true_eq,ih,List.sum_cons,← Int.add_assoc]
    constructor
    · rintro ⟨h,e,p⟩; refine ⟨e,?_⟩; intro l r f
      cases l with
      | nil => simpa
      | cons b bs => simp at f; obtain ⟨rfl,rfl⟩ := f; simpa [Int.add_assoc] using p bs r rfl
    · rintro ⟨e,p⟩; refine ⟨by simpa using p [] (a::xs) rfl,e,?_⟩
      intro l r f; simpa [Int.add_assoc] using p (a::l) r (by simp [f])

theorem balance_spec (xs : List Int) : (!balanced 0 xs) = true ↔
    xs.sum ≠ 0 ∨ ∃ l r, xs = l ++ r ∧ l.sum < 0 := by
  simp [←Bool.not_eq_true,prefixes_ok]; grind

/-- Civil day count from Monday 0001-01-01; leap-day counts at the start of y.
    Date validity and the choice of calendar/epoch are inputs. -/
def ordinal (y m d : Nat) :=
  let k := y-1
  365*k + (k/4 - k/100 + k/400) + ((List.range (m-1)).map (fun i => monthDays y (i+1))).sum + (d-1)

theorem weekday_spec (y m d w : Nat) (ok : w < 7) : decide (ordinal y m d % 7 ≠ w) = true ↔
    ¬∃ weeks, ordinal y m d = 7*weeks+w := by
  rw [decide_eq_true_eq]; apply not_congr
  constructor
  · intro e; exact ⟨ordinal y m d / 7,by omega⟩
  · rintro ⟨k,h⟩; omega

def contenders (xs : List (Int × Bool)) :=
  xs.filter fun r => xs.all fun s => decide (s.1 ≤ r.1)

theorem defeat_spec (xs : List (Int × Bool)) :
    ((contenders xs).any fun a => (contenders xs).any fun b => a.2 != b.2) = true ↔
    ∃ a b, top xs a ∧ top xs b ∧ a.2 ≠ b.2 := by
  simp [contenders, top]; grind

def touch (p q : Band) := decide (max p.1 q.1 ≤ min p.2 q.2)

theorem touch_spec (p q : Band) : touch p q = true ↔ ∃ x, hit p x ∧ hit q x := by
  rw [touch,decide_eq_true_eq]; unfold hit
  constructor
  · intro h; exact ⟨max p.1 q.1,by omega⟩
  · rintro ⟨x,h⟩; omega

theorem empty_spec (xs : List Band) : (!(xs.all (fun p => xs.all (touch p)))) = true ↔
    ¬∃ x, ∀ p ∈ xs, hit p x := by
  rw [←helly1]; simp [←Bool.not_eq_true,touch_spec]

def intersect : List Band → Bool
  | [] => false
  | p::ps => ps.any (touch p) || intersect ps

theorem overlap_spec (xs : List Band) : intersect xs = true ↔
    ¬xs.Pairwise (fun p q => ¬∃ x, hit p x ∧ hit q x) := by
  induction xs with
  | nil => simp [intersect]
  | cons p ps ih => simp only [List.pairwise_cons,intersect,Bool.or_eq_true,List.any_eq_true,ih,touch_spec]; grind
end Juris
