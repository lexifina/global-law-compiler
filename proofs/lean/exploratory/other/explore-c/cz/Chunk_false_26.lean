-- proof-id: pf-262698841f81
import CzModel
theorem chunk_false_26 : allIn false 2600 100 = true := (allFast_eq false 2600 100).symm.trans (by decide +kernel)
