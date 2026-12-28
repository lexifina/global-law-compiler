-- proof-id: pf-0d22ad1daea9
import CzModel
theorem chunk_false_4 : allIn false 400 100 = true := (allFast_eq false 400 100).symm.trans (by decide +kernel)
