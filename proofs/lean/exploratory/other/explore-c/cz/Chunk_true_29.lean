-- proof-id: pf-506676e519e2
import CzModel
theorem chunk_true_29 : allIn true 2900 100 = true := (allFast_eq true 2900 100).symm.trans (by decide +kernel)
