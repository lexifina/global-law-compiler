-- proof-id: pf-b70e7ac9f9e6
import CzModel
theorem chunk_true_2 : allIn true 200 100 = true := (allFast_eq true 200 100).symm.trans (by decide +kernel)
