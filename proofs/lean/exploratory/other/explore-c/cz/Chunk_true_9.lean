-- proof-id: pf-f16e4af037dc
import CzModel
theorem chunk_true_9 : allIn true 900 100 = true := (allFast_eq true 900 100).symm.trans (by decide +kernel)
