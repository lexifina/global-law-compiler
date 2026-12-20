; proof-id: pf-2aaeef7b10db
(declare-const x Int)
(assert (xor (>= x 18) (>= x 19)))
(check-sat)
