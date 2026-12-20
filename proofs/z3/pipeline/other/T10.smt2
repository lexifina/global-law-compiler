; proof-id: pf-870cad6a06e1
(declare-const v Int)(declare-const x Int)
(assert (and (<= 0 v 2) (<= v x) (> x 36) (<= x (+ 36 v))))
(check-sat)
