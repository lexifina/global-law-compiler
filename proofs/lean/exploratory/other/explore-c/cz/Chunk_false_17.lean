-- proof-id: pf-89805b930489
import CzModel
theorem chunk_false_17 : allIn false 1700 100 = true := (allFast_eq false 1700 100).symm.trans (by decide +kernel)
