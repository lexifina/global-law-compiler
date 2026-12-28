-- proof-id: pf-2d76d556af5a
import CzModel
theorem chunk_false_3 : allIn false 300 100 = true := (allFast_eq false 300 100).symm.trans (by decide +kernel)
