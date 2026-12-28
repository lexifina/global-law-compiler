-- proof-id: pf-0569aa59c0f8
import CzModel
theorem chunk_false_13 : allIn false 1300 100 = true := (allFast_eq false 1300 100).symm.trans (by decide +kernel)
