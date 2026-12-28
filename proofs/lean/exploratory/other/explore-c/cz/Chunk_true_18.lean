-- proof-id: pf-9c2b6fcc7f03
import CzModel
theorem chunk_true_18 : allIn true 1800 100 = true := (allFast_eq true 1800 100).symm.trans (by decide +kernel)
