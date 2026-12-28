-- proof-id: pf-2444e2a98aa5
import CzModel
theorem chunk_false_16 : allIn false 1600 100 = true := (allFast_eq false 1600 100).symm.trans (by decide +kernel)
