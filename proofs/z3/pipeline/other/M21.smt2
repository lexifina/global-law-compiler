; proof-id: pf-76ff1b593d22
; Planted change for M20.smt2: only the general ceiling of 50,000 yen applies. The same test must find a fine above the ceiling.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Int) (declare-const top Int) (declare-const city Int)

; a fine above the ceiling exists
; expect: sat
(push 1)
(assert (and (= top 50000) (= city 100000) (<= 0 x city) (> x top)))
(check-sat)
(pop 1)

; the first one is 50001 yen
; expect: unsat
(push 1)
(assert (and (= top 50000) (= city 100000) (<= 0 x city) (not (= (and (> x top) (forall ((y Int)) (=> (and (<= 0 y city) (> y top)) (<= x y)))) (= x 50001)))))
(check-sat)
(pop 1)
