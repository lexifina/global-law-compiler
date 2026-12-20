; Example Z3 encoding: two bands [0, 1000] and [1002, 5000] leave the amount 1001 uncovered.
(declare-const x Int)
(define-fun in1 ((v Int)) Bool (and (<= 0 v) (<= v 1000)))
(define-fun in2 ((v Int)) Bool (and (<= 1002 v) (<= v 5000)))
; Is some amount between 0 and 5000 in neither band? Expected: sat (x = 1001).
(push)
(assert (and (<= 0 x) (<= x 5000) (not (in1 x)) (not (in2 x))))
(check-sat)
(pop)
; If the second band started at 1001, every amount would be covered. Expected: unsat.
(push)
(assert (and (<= 0 x) (<= x 5000) (not (in1 x)) (not (and (<= 1001 x) (<= x 5000)))))
(check-sat)
(pop)
