-- proof-id: pf-5b177103b345
import CzModel
theorem chunk_true_39 : allIn true 3900 100 = true := (allFast_eq true 3900 100).symm.trans (by decide +kernel)
