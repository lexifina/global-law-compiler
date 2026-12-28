; proof-id: pf-e35705b52cff
; Planted fault for N30.smt2 (Czechia): the act raised by one year to 41. The same test must now find who is lost.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Int) (declare-const c Int) (declare-const a Int)

; someone passes the constitution and not the act
; expect: sat
(push 1)
(assert (and (= c 40) (= a 41) (xor (>= x c) (>= x a))))
(check-sat)
(pop 1)

; and only a person aged exactly 40
; expect: unsat
(push 1)
(assert (and (= c 40) (= a 41) (not (= (xor (>= x c) (>= x a)) (= x 40)))))
(check-sat)
(pop 1)
