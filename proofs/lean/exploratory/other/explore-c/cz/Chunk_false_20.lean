-- proof-id: pf-8f2f18ea3635
import CzModel
theorem chunk_false_20 : allIn false 2000 100 = true := (allFast_eq false 2000 100).symm.trans (by decide +kernel)
