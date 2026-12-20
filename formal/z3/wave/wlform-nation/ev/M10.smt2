(declare-const x Int)
(assert (and (> x 75000) (<= x 75000)))
(check-sat)
