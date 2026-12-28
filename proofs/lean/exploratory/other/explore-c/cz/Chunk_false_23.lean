-- proof-id: pf-46a4a5ee1338
import CzModel
theorem chunk_false_23 : allIn false 2300 100 = true := (allFast_eq false 2300 100).symm.trans (by decide +kernel)
