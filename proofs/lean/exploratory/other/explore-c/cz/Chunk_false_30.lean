-- proof-id: pf-07fe77858522
import CzModel
theorem chunk_false_30 : allIn false 3000 100 = true := (allFast_eq false 3000 100).symm.trans (by decide +kernel)
