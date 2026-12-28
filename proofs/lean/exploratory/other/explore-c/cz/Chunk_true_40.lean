-- proof-id: pf-6d6b88153e7a
import CzModel
theorem chunk_true_40 : allIn true 4000 100 = true := (allFast_eq true 4000 100).symm.trans (by decide +kernel)
