-- proof-id: pf-6aeb850b1fa7
import CzModel
theorem chunk_false_5 : allIn false 500 100 = true := (allFast_eq false 500 100).symm.trans (by decide +kernel)
