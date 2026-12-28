; proof-id: pf-1e1cc2a123e5
; Planted change for N60.smt2 (Spain, custody beyond 72 hours): the request is due by hour 48. The gap must close.
; Not a statement about the law.
(set-logic ALL)
(declare-const r Real) (declare-const a Real) (declare-const x Real)

; no moment past hour 72 without a ruling
; expect: unsat
(push 1)
(assert (and (<= 0 r 48) (<= r a (+ r 24)) (<= x (+ 72 (* 7 24))) (< 72 x a)))
(check-sat)
(pop 1)

; a request at hour 48 answered at hour 72 fits
; expect: sat
(push 1)
(assert (and (= r 48) (= a 72) (<= 0 r 48) (<= r a (+ r 24))))
(check-sat)
(pop 1)

; one hour later is too late to close it
; expect: sat
(push 1)
(assert (and (<= 0 r 49) (<= r a (+ r 24)) (< 72 x a)))
(check-sat)
(pop 1)
