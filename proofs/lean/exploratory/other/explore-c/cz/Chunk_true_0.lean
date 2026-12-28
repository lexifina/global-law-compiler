-- proof-id: pf-d828090938c4
import CzModel
theorem chunk_true_0 : allIn true 0 100 = true := (allFast_eq true 0 100).symm.trans (by decide +kernel)
