-- proof-id: pf-d2f699ffa9c3
import CzModel
theorem chunk_false_1 : allIn false 100 100 = true := (allFast_eq false 100 100).symm.trans (by decide +kernel)
