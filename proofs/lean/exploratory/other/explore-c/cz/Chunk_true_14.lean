-- proof-id: pf-a522f6cf1db1
import CzModel
theorem chunk_true_14 : allIn true 1400 100 = true := (allFast_eq true 1400 100).symm.trans (by decide +kernel)
