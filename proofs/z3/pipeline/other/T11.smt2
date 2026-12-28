; proof-id: pf-ff1557907fdb
; Planted change for T10.smt2 (arrest at sea, Colombia): the code counts from arrival too. No late handover may remain.
; This is how the court has the paragraph read since C-239/12.
; Not a statement about the law.
(set-logic ALL)
(declare-const v Int) (declare-const x Int) (declare-const n Int)

; no handover within the code is late
; expect: unsat
(push 1)
(assert (and (<= 0 v) (<= v x) (> x 36) (<= x (+ 36 0))))
(check-sat)
(pop 1)

; a handover at the last hour fits both
; expect: sat
(push 1)
(assert (and (= v 2) (= x 36) (<= v x) (<= x (+ 36 0))))
(check-sat)
(pop 1)
