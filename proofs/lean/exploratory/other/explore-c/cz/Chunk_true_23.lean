-- proof-id: pf-50770dc516ce
import CzModel
theorem chunk_true_23 : allIn true 2300 100 = true := (allFast_eq true 2300 100).symm.trans (by decide +kernel)
