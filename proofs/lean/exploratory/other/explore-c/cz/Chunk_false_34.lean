-- proof-id: pf-358f9ebb7200
import CzModel
theorem chunk_false_34 : allIn false 3400 100 = true := (allFast_eq false 3400 100).symm.trans (by decide +kernel)
