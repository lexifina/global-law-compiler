-- proof-id: pf-bfbc193e25f4
import CzModel
theorem chunk_false_25 : allIn false 2500 100 = true := (allFast_eq false 2500 100).symm.trans (by decide +kernel)
