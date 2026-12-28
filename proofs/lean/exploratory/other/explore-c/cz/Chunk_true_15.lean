-- proof-id: pf-c541eea5e92c
import CzModel
theorem chunk_true_15 : allIn true 1500 100 = true := (allFast_eq true 1500 100).symm.trans (by decide +kernel)
