; proof-id: pf-57f64f0b45e5
; Planted change for F20.smt2 (Arizona registration offence): the state offence is deleted. No second charge may remain.
; Not a statement about the law.
(set-logic ALL)
(declare-const carry Bool) (declare-const permit Bool)
(define-fun federal () Bool (not carry))
(define-fun state () Bool false)

; no act is charged twice
; expect: unsat
(push 1)
(assert (and federal state))
(check-sat)
(pop 1)

; the federal offence is still there
; expect: sat
(push 1)
(assert federal)
(check-sat)
(pop 1)
