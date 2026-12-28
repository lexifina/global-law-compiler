-- proof-id: pf-0aa738d16185
import CzModel
theorem chunk_false_37 : allIn false 3700 100 = true := (allFast_eq false 3700 100).symm.trans (by decide +kernel)
