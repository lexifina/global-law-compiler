-- proof-id: pf-c51aa0410cba
import CzModel
theorem chunk_true_16 : allIn true 1600 100 = true := (allFast_eq true 1600 100).symm.trans (by decide +kernel)
