-- proof-id: pf-a691ffa095ed
import CzModel
theorem chunk_true_17 : allIn true 1700 100 = true := (allFast_eq true 1700 100).symm.trans (by decide +kernel)
