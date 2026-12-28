-- proof-id: pf-03348e2051a5
import CzModel
theorem chunk_false_38 : allIn false 3800 100 = true := (allFast_eq false 3800 100).symm.trans (by decide +kernel)
