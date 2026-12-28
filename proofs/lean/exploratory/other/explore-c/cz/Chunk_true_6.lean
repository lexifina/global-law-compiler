-- proof-id: pf-2e52b69b8579
import CzModel
theorem chunk_true_6 : allIn true 600 100 = true := (allFast_eq true 600 100).symm.trans (by decide +kernel)
