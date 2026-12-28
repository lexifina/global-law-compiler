-- proof-id: pf-1cbddc7d3bd8
import CzModel
theorem chunk_true_36 : allIn true 3600 100 = true := (allFast_eq true 3600 100).symm.trans (by decide +kernel)
