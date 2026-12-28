-- proof-id: pf-9e04bd2867f1
import CzModel
theorem chunk_false_19 : allIn false 1900 100 = true := (allFast_eq false 1900 100).symm.trans (by decide +kernel)
