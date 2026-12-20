; proof-id: pf-75b91dc68930
(declare-const x Int)
(assert (xor (>= x 21) (>= x 21)))
(check-sat)
