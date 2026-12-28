-- proof-id: pf-aff219b67ed1
import CzModel
theorem chunk_true_37 : allIn true 3700 100 = true := (allFast_eq true 3700 100).symm.trans (by decide +kernel)
