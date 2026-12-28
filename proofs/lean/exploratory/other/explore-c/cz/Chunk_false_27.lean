-- proof-id: pf-1f8efee12e36
import CzModel
theorem chunk_false_27 : allIn false 2700 100 = true := (allFast_eq false 2700 100).symm.trans (by decide +kernel)
