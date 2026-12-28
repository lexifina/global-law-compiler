-- proof-id: pf-45b791406376
import CzModel
theorem chunk_true_22 : allIn true 2200 100 = true := (allFast_eq true 2200 100).symm.trans (by decide +kernel)
