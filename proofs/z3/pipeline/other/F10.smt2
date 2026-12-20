; proof-id: pf-2c519950a9aa
(declare-const x Int)
(assert (and (<= 0 x 1) (not (<= x 0))))
(check-sat)
