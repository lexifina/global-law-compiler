-- proof-id: pf-2b943766bf32
import CzModel
theorem chunk_false_6 : allIn false 600 100 = true := (allFast_eq false 600 100).symm.trans (by decide +kernel)
