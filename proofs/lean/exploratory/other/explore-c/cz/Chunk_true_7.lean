-- proof-id: pf-eae3fef4563d
import CzModel
theorem chunk_true_7 : allIn true 700 100 = true := (allFast_eq true 700 100).symm.trans (by decide +kernel)
