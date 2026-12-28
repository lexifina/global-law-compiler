-- proof-id: pf-6cf3e03efee1
import CzModel
theorem chunk_false_36 : allIn false 3600 100 = true := (allFast_eq false 3600 100).symm.trans (by decide +kernel)
