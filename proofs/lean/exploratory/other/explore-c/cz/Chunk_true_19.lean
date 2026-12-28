-- proof-id: pf-f8baff160cd7
import CzModel
theorem chunk_true_19 : allIn true 1900 100 = true := (allFast_eq true 1900 100).symm.trans (by decide +kernel)
