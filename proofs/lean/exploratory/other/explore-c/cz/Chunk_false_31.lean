-- proof-id: pf-244e97d9c39e
import CzModel
theorem chunk_false_31 : allIn false 3100 100 = true := (allFast_eq false 3100 100).symm.trans (by decide +kernel)
