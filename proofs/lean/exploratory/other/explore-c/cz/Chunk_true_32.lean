-- proof-id: pf-a5e49464342a
import CzModel
theorem chunk_true_32 : allIn true 3200 100 = true := (allFast_eq true 3200 100).symm.trans (by decide +kernel)
