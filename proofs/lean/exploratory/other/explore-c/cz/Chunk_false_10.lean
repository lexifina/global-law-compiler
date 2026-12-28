-- proof-id: pf-0742da3f7b7c
import CzModel
theorem chunk_false_10 : allIn false 1000 100 = true := (allFast_eq false 1000 100).symm.trans (by decide +kernel)
