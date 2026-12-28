-- proof-id: pf-0320c39312b9
import CzModel
theorem chunk_false_22 : allIn false 2200 100 = true := (allFast_eq false 2200 100).symm.trans (by decide +kernel)
