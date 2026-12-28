-- proof-id: pf-77a200a6cc8f
import CzModel
theorem chunk_true_41 : allIn true 4100 100 = true := (allFast_eq true 4100 100).symm.trans (by decide +kernel)
