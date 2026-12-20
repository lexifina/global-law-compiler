; proof-id: pf-02e9000cfe31
(declare-const x Int)
(assert (xor (>= x 40) (>= x 40)))
(check-sat)
