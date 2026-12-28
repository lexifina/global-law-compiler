-- proof-id: pf-1310844cb129
import CzModel
theorem chunk_false_2 : allIn false 200 100 = true := (allFast_eq false 200 100).symm.trans (by decide +kernel)
