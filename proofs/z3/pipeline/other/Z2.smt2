; proof-id: pf-bd63ca4faa98
; Albania: Law 9084 of 2003 article 16, new article 14(1) of Law 8610 on money laundering, the range of the fine.
; Text: "nga 50 000 (pesëdhjetë mijë) lekë deri në 10 (dhjetë milionë) lekë": the upper end is 10 in figures and ten million in words.
; Encoded: f the fine in lek. Held text: albania-law/ligj/2003/9084/tekst.md, article 16, with these words.
(set-logic ALL)
(declare-const f Real) (declare-const u Real)

; no fine fits the figures
; expect: unsat
(push 1)
(assert (and (>= f 50000) (<= f 10)))
(check-sat)
(pop 1)

; a fine fits the words
; expect: sat
(push 1)
(assert (and (>= f 50000) (<= f 10000000)))
(check-sat)
(pop 1)

; any upper end u in figures: a fine exists exactly when u is at least 50,000
; expect: unsat
(push 1)
(assert (not (= (exists ((g Real)) (and (>= g 50000) (<= g u))) (>= u 50000))))
(check-sat)
(pop 1)

; control: words without "million" (ten thousand) leave no fine either
; expect: unsat
(push 1)
(assert (and (>= f 50000) (<= f 10000)))
(check-sat)
(pop 1)
