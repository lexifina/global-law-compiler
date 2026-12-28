-- proof-id: pf-2515951b577c
import CzModel
theorem chunk_false_15 : allIn false 1500 100 = true := (allFast_eq false 1500 100).symm.trans (by decide +kernel)
