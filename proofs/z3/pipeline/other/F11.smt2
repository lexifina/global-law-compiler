; proof-id: pf-aa3bd113f2da
(declare-const x Int)
(assert (and (<= 0 x 1) (not (<= x 1))))
(check-sat)
