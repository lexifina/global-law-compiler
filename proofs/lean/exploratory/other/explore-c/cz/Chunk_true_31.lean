-- proof-id: pf-2fe0798e0e31
import CzModel
theorem chunk_true_31 : allIn true 3100 100 = true := (allFast_eq true 3100 100).symm.trans (by decide +kernel)
