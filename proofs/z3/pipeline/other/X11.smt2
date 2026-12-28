; proof-id: pf-e65f07460656
; Planted fault for X10.smt2 ("contractor", Ireland): the 2003 act points back to the 1939 act. The definition becomes circular.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Bool) (declare-const a Bool) (declare-const b Bool) (declare-const c Bool) (declare-const d Bool)

; two answers fit the same facts
; expect: sat
(push 1)
(assert (and (= a b) (= b a) (= c d) (= d c) (distinct b d)))
(check-sat)
(pop 1)

; and either answer fits, whatever the facts
; expect: unsat
(push 1)
(assert (not (and (exists ((a Bool)) (and (= a b) (= b a))) (exists ((a Bool)) (and (= a (not b)) (= (not b) a))))))
(check-sat)
(pop 1)
