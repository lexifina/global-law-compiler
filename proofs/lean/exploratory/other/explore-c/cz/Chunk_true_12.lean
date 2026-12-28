-- proof-id: pf-04ea2e44b573
import CzModel
theorem chunk_true_12 : allIn true 1200 100 = true := (allFast_eq true 1200 100).symm.trans (by decide +kernel)
