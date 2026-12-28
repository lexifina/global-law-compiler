-- proof-id: pf-a2f4c071a42c
import CzModel
theorem chunk_true_24 : allIn true 2400 100 = true := (allFast_eq true 2400 100).symm.trans (by decide +kernel)
