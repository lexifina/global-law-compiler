(declare-const x Int)
(assert (and (<= 515 x) (< x 725) false))
(check-sat)
