-- proof-id: pf-88e30089dee0
import CzModel
theorem chunk_true_21 : allIn true 2100 100 = true := (allFast_eq true 2100 100).symm.trans (by decide +kernel)
