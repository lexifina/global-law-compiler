; proof-id: pf-89bf41a9a2cc
; Planted fault for N10.smt2 (Estonia): the act raised by one year to 19. The same test must now find who is lost.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Int) (declare-const c Int) (declare-const a Int)

; someone passes the constitution and not the act
; expect: sat
(push 1)
(assert (and (= c 18) (= a 19) (xor (>= x c) (>= x a))))
(check-sat)
(pop 1)

; and only a person aged exactly 18
; expect: unsat
(push 1)
(assert (and (= c 18) (= a 19) (not (= (xor (>= x c) (>= x a)) (= x 18)))))
(check-sat)
(pop 1)
