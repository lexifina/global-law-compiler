-- proof-id: pf-d8f6efe7c8d4
import CzModel
theorem chunk_false_9 : allIn false 900 100 = true := (allFast_eq false 900 100).symm.trans (by decide +kernel)
