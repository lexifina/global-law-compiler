; proof-id: pf-6c63776f4c45
(declare-const x Int)
(assert (and (<= 0 x 10) (>= x 4)))
(check-sat)
