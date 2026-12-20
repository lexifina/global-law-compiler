; proof-id: pf-1f72c91a3ff6
(declare-const x Int)
(assert (xor (>= x 21) (>= x 22)))
(check-sat)
