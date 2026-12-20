(declare-const x Int)
(assert (xor (>= x 21) (>= x 22)))
(check-sat)
