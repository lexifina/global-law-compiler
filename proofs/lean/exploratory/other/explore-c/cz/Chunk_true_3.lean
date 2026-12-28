-- proof-id: pf-b89341949be8
import CzModel
theorem chunk_true_3 : allIn true 300 100 = true := (allFast_eq true 300 100).symm.trans (by decide +kernel)
