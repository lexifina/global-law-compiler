-- proof-id: pf-6a376d011573
import CzModel
theorem chunk_false_43 : allIn false 4300 7 = true := (allFast_eq false 4300 7).symm.trans (by decide +kernel)
