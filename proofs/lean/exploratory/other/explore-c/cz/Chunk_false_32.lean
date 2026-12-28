-- proof-id: pf-03003c4f854d
import CzModel
theorem chunk_false_32 : allIn false 3200 100 = true := (allFast_eq false 3200 100).symm.trans (by decide +kernel)
