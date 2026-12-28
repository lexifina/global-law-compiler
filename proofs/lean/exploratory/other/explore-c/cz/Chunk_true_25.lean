-- proof-id: pf-6a91c72336ae
import CzModel
theorem chunk_true_25 : allIn true 2500 100 = true := (allFast_eq true 2500 100).symm.trans (by decide +kernel)
