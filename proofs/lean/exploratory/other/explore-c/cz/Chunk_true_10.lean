-- proof-id: pf-07b3befb253b
import CzModel
theorem chunk_true_10 : allIn true 1000 100 = true := (allFast_eq true 1000 100).symm.trans (by decide +kernel)
