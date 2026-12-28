-- proof-id: pf-002db8de343d
import CzModel
theorem chunk_true_11 : allIn true 1100 100 = true := (allFast_eq true 1100 100).symm.trans (by decide +kernel)
