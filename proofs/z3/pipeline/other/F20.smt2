; proof-id: pf-24e4b2add833
(declare-const x Int)
(assert (and (<= 0 x 1) (= x 0) true))
(check-sat)
