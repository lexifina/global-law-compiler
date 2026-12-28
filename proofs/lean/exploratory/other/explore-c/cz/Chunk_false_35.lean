-- proof-id: pf-240cee8b658e
import CzModel
theorem chunk_false_35 : allIn false 3500 100 = true := (allFast_eq false 3500 100).symm.trans (by decide +kernel)
