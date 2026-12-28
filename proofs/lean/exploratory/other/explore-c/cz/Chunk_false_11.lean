-- proof-id: pf-f2895b683473
import CzModel
theorem chunk_false_11 : allIn false 1100 100 = true := (allFast_eq false 1100 100).symm.trans (by decide +kernel)
