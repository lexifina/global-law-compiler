; proof-id: pf-c66606bfe5af
(declare-const r Real) (declare-const a Real) (declare-const x Real)
(assert (and (<= 0 r) (< r 72) (<= r a (+ r 24)) (<= x (+ 72 (* 7 24))) (< 72 x a)))
(check-sat)
