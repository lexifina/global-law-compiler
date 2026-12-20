; proof-id: pf-1e1cc2a123e5
(declare-const r Real) (declare-const a Real) (declare-const x Real)
(assert (and (<= 0 r) (<= r 48) (<= r a (+ r 24)) (<= x (+ 72 (* 7 24))) (< 72 x a)))
(check-sat)
