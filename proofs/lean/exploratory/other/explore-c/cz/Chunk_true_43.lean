-- proof-id: pf-afd5a96b68ba
import CzModel
theorem chunk_true_43 : allIn true 4300 7 = true := (allFast_eq true 4300 7).symm.trans (by decide +kernel)
