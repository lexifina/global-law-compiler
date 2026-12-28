-- proof-id: pf-7e49724bc0e2
import CzModel
theorem chunk_false_39 : allIn false 3900 100 = true := (allFast_eq false 3900 100).symm.trans (by decide +kernel)
