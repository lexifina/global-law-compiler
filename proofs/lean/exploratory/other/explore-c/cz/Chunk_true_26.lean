-- proof-id: pf-bb4d327db9e7
import CzModel
theorem chunk_true_26 : allIn true 2600 100 = true := (allFast_eq true 2600 100).symm.trans (by decide +kernel)
