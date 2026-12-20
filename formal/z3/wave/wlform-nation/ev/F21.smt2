(declare-const x Int)
(assert (and (<= 0 x 1) (= x 0) false))
(check-sat)
