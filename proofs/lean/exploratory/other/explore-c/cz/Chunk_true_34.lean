-- proof-id: pf-b715b2a61ac1
import CzModel
theorem chunk_true_34 : allIn true 3400 100 = true := (allFast_eq true 3400 100).symm.trans (by decide +kernel)
