-- proof-id: pf-56f6144de58e
import CzModel
theorem chunk_false_42 : allIn false 4200 100 = true := (allFast_eq false 4200 100).symm.trans (by decide +kernel)
