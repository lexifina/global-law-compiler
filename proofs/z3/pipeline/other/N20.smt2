; proof-id: pf-bf6e40de7658
(declare-const x Int)
(assert (xor (>= x 18) (>= x 18)))
(check-sat)
