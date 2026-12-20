; proof-id: pf-7dfafd45905b
(declare-const x Int)
(assert (and (> x 100000) (<= x 100000)))
(check-sat)
