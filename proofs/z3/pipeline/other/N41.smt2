; proof-id: pf-1f72c91a3ff6
; Planted fault for N40.smt2 (Slovakia): the act raised by one year to 22. The same test must now find who is lost.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Int) (declare-const c Int) (declare-const a Int)

; someone passes the constitution and not the act
; expect: sat
(push 1)
(assert (and (= c 21) (= a 22) (xor (>= x c) (>= x a))))
(check-sat)
(pop 1)

; and only a person aged exactly 21
; expect: unsat
(push 1)
(assert (and (= c 21) (= a 22) (not (= (xor (>= x c) (>= x a)) (= x 21)))))
(check-sat)
(pop 1)
