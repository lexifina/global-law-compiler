-- proof-id: pf-341745a80587
import CzModel
theorem chunk_true_5 : allIn true 500 100 = true := (allFast_eq true 500 100).symm.trans (by decide +kernel)
