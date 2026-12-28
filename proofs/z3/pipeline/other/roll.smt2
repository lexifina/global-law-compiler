; proof-id: pf-3703f3ed99cb
; Planted change for Z5.smt2 (signatures in Spain): the number of voters on the roll no longer limits the signatures.
; The impossibility must disappear, so it rests on the roll. Not a statement about the law.
(set-logic ALL)
(declare-const p Int) (declare-const s Int) (declare-const r Int)
(define-fun printed () Bool (or (< p 5000) (<= 5001 p 10000) (<= 10001 p 50000) (<= 50001 p 150000) (<= 150001 p 300000) (<= 300001 p 1000000)))

; 8,000 signatures appear in a town of 5,000
; expect: sat
(push 1)
(assert (and (<= 4000 p 1000000) (<= 0 s) (not printed) (>= s 8000)))
(check-sat)
(pop 1)

; and with a roll of 4,000 they do not
; expect: unsat
(push 1)
(assert (and (<= 4000 p 1000000) (<= 0 s 4000) (not printed) (>= s 8000)))
(check-sat)
(pop 1)
