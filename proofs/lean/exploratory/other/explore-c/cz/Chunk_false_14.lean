-- proof-id: pf-f7e8ccece06a
import CzModel
theorem chunk_false_14 : allIn false 1400 100 = true := (allFast_eq false 1400 100).symm.trans (by decide +kernel)
