; proof-id: pf-aa3bd113f2da
; Planted change for F10.smt2 (Berlin rent act): the federal law also hands over the price rule. Nothing may be left outside.
; Not a statement about the law.
(set-logic ALL)
(declare-datatypes ((Act 0)) (((marks) (price))))
(declare-const x Act) (declare-fun granted (Act) Bool)

; nothing is outside the grant
; expect: unsat
(push 1)
(assert (and (granted marks) (granted price) (not (granted x))))
(check-sat)
(pop 1)

; the premises can be met
; expect: sat
(push 1)
(assert (and (granted marks) (granted price)))
(check-sat)
(pop 1)
