-- proof-id: pf-1e2e4847be0f
import CzModel
theorem chunk_false_12 : allIn false 1200 100 = true := (allFast_eq false 1200 100).symm.trans (by decide +kernel)
