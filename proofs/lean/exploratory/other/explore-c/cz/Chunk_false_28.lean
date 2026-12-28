-- proof-id: pf-41bfd05f731c
import CzModel
theorem chunk_false_28 : allIn false 2800 100 = true := (allFast_eq false 2800 100).symm.trans (by decide +kernel)
