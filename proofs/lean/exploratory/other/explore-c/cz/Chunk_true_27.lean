-- proof-id: pf-d1ec520fa53e
import CzModel
theorem chunk_true_27 : allIn true 2700 100 = true := (allFast_eq true 2700 100).symm.trans (by decide +kernel)
