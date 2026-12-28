-- proof-id: pf-98839ee27b2c
import CzModel
theorem chunk_false_33 : allIn false 3300 100 = true := (allFast_eq false 3300 100).symm.trans (by decide +kernel)
