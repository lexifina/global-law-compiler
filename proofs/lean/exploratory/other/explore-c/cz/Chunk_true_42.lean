-- proof-id: pf-37136728ebfe
import CzModel
theorem chunk_true_42 : allIn true 4200 100 = true := (allFast_eq true 4200 100).symm.trans (by decide +kernel)
