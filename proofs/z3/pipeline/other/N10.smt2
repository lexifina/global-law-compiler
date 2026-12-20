; proof-id: pf-87920c7be39d
(declare-const x Int)
(assert (xor (>= x 18) (>= x 18)))
(check-sat)
