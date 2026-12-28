-- proof-id: pf-49ab9bc08a98
import CzModel
theorem chunk_true_4 : allIn true 400 100 = true := (allFast_eq true 400 100).symm.trans (by decide +kernel)
