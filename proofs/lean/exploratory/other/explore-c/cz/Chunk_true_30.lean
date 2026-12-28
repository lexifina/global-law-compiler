-- proof-id: pf-41ea8489708e
import CzModel
theorem chunk_true_30 : allIn true 3000 100 = true := (allFast_eq true 3000 100).symm.trans (by decide +kernel)
