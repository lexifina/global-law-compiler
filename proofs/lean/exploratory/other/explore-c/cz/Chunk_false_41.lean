-- proof-id: pf-fb1db43a99ae
import CzModel
theorem chunk_false_41 : allIn false 4100 100 = true := (allFast_eq false 4100 100).symm.trans (by decide +kernel)
