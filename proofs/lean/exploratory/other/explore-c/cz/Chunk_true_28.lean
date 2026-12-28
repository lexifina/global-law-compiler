-- proof-id: pf-e1e8c73784c1
import CzModel
theorem chunk_true_28 : allIn true 2800 100 = true := (allFast_eq true 2800 100).symm.trans (by decide +kernel)
