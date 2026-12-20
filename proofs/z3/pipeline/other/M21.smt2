; proof-id: pf-76ff1b593d22
(declare-const x Int)
(assert (and (> x 50000) (<= x 100000)))
(check-sat)
