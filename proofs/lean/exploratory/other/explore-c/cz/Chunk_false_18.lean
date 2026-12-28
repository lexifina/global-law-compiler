-- proof-id: pf-2973a4931aa6
import CzModel
theorem chunk_false_18 : allIn false 1800 100 = true := (allFast_eq false 1800 100).symm.trans (by decide +kernel)
