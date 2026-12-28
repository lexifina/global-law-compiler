-- proof-id: pf-0998c0868ff8
import CzModel
theorem chunk_false_29 : allIn false 2900 100 = true := (allFast_eq false 2900 100).symm.trans (by decide +kernel)
