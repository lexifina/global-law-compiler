import Closed
namespace Council
open Packed
set_option maxHeartbeats 2000000
set_option maxRecDepth 4000
-- True data. Alter one bit, one scalar and the high end of one slack.
example : verify v0 t0 {input0 with side := input0.side ^^^ (1 <<< (32 * 32767))} = false := by
  decide +kernel
example : verify v0 {t0 with cut := t0.cut + 1} input0 = false := by decide +kernel
example : verify v1 t1 {input1 with personGap := input1.personGap ^^^ (1 <<< (32 * 32767))} = false := by
  decide +kernel
-- Unobserved bits must not matter. A real control on the other cut.
example : verify v1 t1 {input1 with unit := input1.unit, side := input1.side ||| 2} = true := by
  decide +kernel
end Council
