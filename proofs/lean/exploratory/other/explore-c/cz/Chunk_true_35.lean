-- proof-id: pf-11534bab06a4
import CzModel
theorem chunk_true_35 : allIn true 3500 100 = true := (allFast_eq true 3500 100).symm.trans (by decide +kernel)
