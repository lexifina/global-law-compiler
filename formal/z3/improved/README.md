# Numbers in these files

28 files here contain numerals and no induction. They are of two kinds.

**The numbers are the case.** `peer`, `clamp`, `bundles`, `days`, `scope`, `loss`, `jointpanel`, `panel` (w07) and
`kit-limits-mixed-4e49d9f85959/cells` have only yes-or-no unknowns: one per slot of a given schedule or rule. A numeral
says how many slots must or may be chosen. Every query runs over all assignments, so it is exact. Another number would be
another schedule, not a more general statement.

**The numbers are steps or examples.** In the other 19 (15 different files) the limits and values are free whole or real
numbers. A numeral is a step such as "one more", the divisor of a midpoint, or the value of an example. They give 199
different `unsat` answers. 164 of these fix no value, so they hold for all numbers. 35 fix at least one, and 21 of those
fix them all: each is the second half of a search for the smallest or nearest example and belongs to the `sat` answer
beside it. `energy.smt2` is such a search for one four-entry schedule and claims nothing beyond it.
<!-- glc-prov: method -->
