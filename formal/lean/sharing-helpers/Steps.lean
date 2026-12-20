import Week
import Std
namespace Transition
open Juris
inductive Elapsed : Nat → Nat → Nat → Nat → Prop where
 | epoch : Elapsed 1 1 1 0
 | day {y m d n} (p : Elapsed y m d n) (h : d < monthDays y m) : Elapsed y m (d+1) (n+1)
 | month {y m n} (p : Elapsed y m (monthDays y m) n) (h : m < 12) : Elapsed y (m+1) 1 (n+1)
 | year {y n} (p : Elapsed y 12 (monthDays y 12) n) : Elapsed (y+1) 1 1 (n+1)

end Transition
