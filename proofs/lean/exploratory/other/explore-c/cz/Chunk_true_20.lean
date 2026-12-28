-- proof-id: pf-404a1321ccc5
import CzModel
theorem chunk_true_20 : allIn true 2000 100 = true := (allFast_eq true 2000 100).symm.trans (by decide +kernel)
