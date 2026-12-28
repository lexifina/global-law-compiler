-- proof-id: pf-5347900bc2a9
import CzModel
theorem chunk_false_0 : allIn false 0 100 = true := (allFast_eq false 0 100).symm.trans (by decide +kernel)
