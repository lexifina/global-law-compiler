-- proof-id: pf-b5723be10efc
import CzModel
theorem chunk_true_1 : allIn true 100 100 = true := (allFast_eq true 100 100).symm.trans (by decide +kernel)
