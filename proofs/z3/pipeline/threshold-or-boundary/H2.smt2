; proof-id: pf-1dc8d157c1a1
; Albania: Law 9084 of 2003 article 16, new article 14(1) of Law 8610 on money laundering, the range of the fine.
; Text: "nga 50 000 (pesëdhjetë mijë) lekë deri në 10 (dhjetë milionë) lekë": the upper end is 10 in figures and ten million in words.
; Encoded: f the fine in lek. Held text: albania-law/ligj/2003/9084/tekst.md, article 16, with these words.
; The same range at the amounts around each end.
(set-logic ALL)
(declare-const f Real) (declare-const u Real)

; 9: below the minimum, within both upper ends
; expect: unsat
(push 1)
(assert (and (= f 9) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 6)))
(check-sat)
(pop 1)

; 10: the same
; expect: unsat
(push 1)
(assert (and (= f 10) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 6)))
(check-sat)
(pop 1)

; 11: above the figure, below the minimum
; expect: unsat
(push 1)
(assert (and (= f 11) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 4)))
(check-sat)
(pop 1)

; 49999: below the minimum
; expect: unsat
(push 1)
(assert (and (= f 49999) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 4)))
(check-sat)
(pop 1)

; 50000: fits the words only
; expect: unsat
(push 1)
(assert (and (= f 50000) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 5)))
(check-sat)
(pop 1)

; 10000000: fits the words only
; expect: unsat
(push 1)
(assert (and (= f 10000000) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 5)))
(check-sat)
(pop 1)

; 10000001: too high for both
; expect: unsat
(push 1)
(assert (and (= f 10000001) (distinct (+ (ite (>= f 50000) 1 0) (ite (<= f 10) 2 0) (ite (<= f 10000000) 4 0)) 1)))
(check-sat)
(pop 1)

; any upper end u in figures: a fine exists exactly when u is at least 50,000
; expect: unsat
(push 1)
(assert (not (= (exists ((g Real)) (and (>= g 50000) (<= g u))) (>= u 50000))))
(check-sat)
(pop 1)

; control: with 10,000,000 in figures a fine exists
; expect: sat
(push 1)
(assert (and (= u 10000000) (>= f 50000) (<= f u)))
(check-sat)
(pop 1)
