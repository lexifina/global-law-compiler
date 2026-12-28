-- proof-id: pf-0aee3ae9882c
import CzModel
theorem chunk_false_21 : allIn false 2100 100 = true := (allFast_eq false 2100 100).symm.trans (by decide +kernel)
