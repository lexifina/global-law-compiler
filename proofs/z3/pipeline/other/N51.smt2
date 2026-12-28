; proof-id: pf-6c63776f4c45
; Planted fault for N50.smt2 (Arkansas term limit): four terms instead of three. The first person kept out moves with it.
; Not a statement about the law.
(set-logic ALL)
(declare-const x Int)

; someone is still kept out
; expect: sat
(push 1)
(assert (and (>= x 0) (>= x 4)))
(check-sat)
(pop 1)

; three terms no longer keep anyone out
; expect: unsat
(push 1)
(assert (and (= x 3) (>= x 4)))
(check-sat)
(pop 1)

; the changed figure changes the answer for three terms only
; expect: unsat
(push 1)
(assert (not (= (xor (>= x 3) (>= x 4)) (= x 3))))
(check-sat)
(pop 1)
