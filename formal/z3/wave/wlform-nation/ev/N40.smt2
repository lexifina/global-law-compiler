(declare-const x Int)
(assert (xor (>= x 21) (>= x 21)))
(check-sat)
