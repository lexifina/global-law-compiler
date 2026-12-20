(declare-const x Int)
(assert (xor (>= x 40) (>= x 40)))
(check-sat)
