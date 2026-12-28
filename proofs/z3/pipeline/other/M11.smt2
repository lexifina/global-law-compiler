; proof-id: pf-72c004e8ff67
; Planted change for M10.smt2: the city ceiling is one cent higher. The same test must find a fine above the ceiling.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Int) (declare-const top Int) (declare-const city Int)

; a fine above the ceiling exists
; expect: sat
(push 1)
(assert (and (= top 75000) (= city 75001) (<= 0 x city) (> x top)))
(check-sat)
(pop 1)

; the first one is 75001 cents
; expect: unsat
(push 1)
(assert (and (= top 75000) (= city 75001) (<= 0 x city) (not (= (and (> x top) (forall ((y Int)) (=> (and (<= 0 y city) (> y top)) (<= x y)))) (= x 75001)))))
(check-sat)
(pop 1)
