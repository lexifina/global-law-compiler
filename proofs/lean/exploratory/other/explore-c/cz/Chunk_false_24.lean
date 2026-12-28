-- proof-id: pf-bc528e5a46ba
import CzModel
theorem chunk_false_24 : allIn false 2400 100 = true := (allFast_eq false 2400 100).symm.trans (by decide +kernel)
