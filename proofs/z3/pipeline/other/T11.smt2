; proof-id: pf-ff1557907fdb
(declare-const v Int)(declare-const x Int)
(assert (and (<= 0 v 2) (<= v x) (> x 36) (<= x (+ 36 0))))
(check-sat)
