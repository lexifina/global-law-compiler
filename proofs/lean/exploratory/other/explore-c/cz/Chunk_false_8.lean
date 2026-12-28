-- proof-id: pf-e6fbe9e30a68
import CzModel
theorem chunk_false_8 : allIn false 800 100 = true := (allFast_eq false 800 100).symm.trans (by decide +kernel)
