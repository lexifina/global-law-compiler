; proof-id: pf-57f64f0b45e5
(declare-const x Int)
(assert (and (<= 0 x 1) (= x 0) false))
(check-sat)
