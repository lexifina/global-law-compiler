-- proof-id: pf-cd435fa64d78
import CzModel
theorem chunk_false_40 : allIn false 4000 100 = true := (allFast_eq false 4000 100).symm.trans (by decide +kernel)
