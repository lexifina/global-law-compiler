(declare-const x Int)
(assert (and (> x 50000) (<= x 100000)))
(check-sat)
