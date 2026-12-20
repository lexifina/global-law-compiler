; proof-id: pf-72c004e8ff67
(declare-const x Int)
(assert (and (> x 75000) (<= x 75001)))
(check-sat)
