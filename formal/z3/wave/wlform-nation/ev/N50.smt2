(declare-const x Int)
(assert (and (<= 0 x 10) (>= x 3)))
(check-sat)
