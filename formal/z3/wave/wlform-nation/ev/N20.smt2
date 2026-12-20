(declare-const x Int)
(assert (xor (>= x 18) (>= x 18)))
(check-sat)
