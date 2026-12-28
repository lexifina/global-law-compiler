; proof-id: pf-789d617bee0a
; Planted change for F30.smt2 (Georgia minimum wage): the exception for employers under the federal act is removed.
; The same test must now find wages between the two floors. Not a statement about the law.
(set-logic ALL)
(declare-const x Int) (declare-const covered Bool)
(define-fun applies () Bool true)

; a covered employee has a second, lower floor
; expect: sat
(push 1)
(assert (and covered applies (<= 515 x) (< x 725)))
(check-sat)
(pop 1)

; even so, no wage at the federal floor breaks the state one
; expect: unsat
(push 1)
(assert (and covered (>= x 725) (< x 515)))
(check-sat)
(pop 1)
