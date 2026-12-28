-- proof-id: pf-9b42067a688b
import CzModel
theorem chunk_false_7 : allIn false 700 100 = true := (allFast_eq false 700 100).symm.trans (by decide +kernel)
