-- proof-id: pf-25ae1abf95a3
import CzModel
theorem chunk_true_33 : allIn true 3300 100 = true := (allFast_eq true 3300 100).symm.trans (by decide +kernel)
