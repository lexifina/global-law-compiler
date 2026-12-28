-- proof-id: pf-77047d1f3184
import CzModel
theorem chunk_true_13 : allIn true 1300 100 = true := (allFast_eq true 1300 100).symm.trans (by decide +kernel)
