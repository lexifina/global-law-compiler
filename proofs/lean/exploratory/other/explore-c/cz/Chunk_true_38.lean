-- proof-id: pf-4bf9bd453972
import CzModel
theorem chunk_true_38 : allIn true 3800 100 = true := (allFast_eq true 3800 100).symm.trans (by decide +kernel)
