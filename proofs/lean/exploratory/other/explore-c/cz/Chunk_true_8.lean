-- proof-id: pf-b8a2697e33fb
import CzModel
theorem chunk_true_8 : allIn true 800 100 = true := (allFast_eq true 800 100).symm.trans (by decide +kernel)
