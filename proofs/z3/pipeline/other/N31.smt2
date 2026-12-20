; proof-id: pf-e35705b52cff
(declare-const x Int)
(assert (xor (>= x 40) (>= x 41)))
(check-sat)
