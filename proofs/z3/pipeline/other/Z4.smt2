; proof-id: pf-9a6e83f26b02
; Philippines: Republic Act 11391 section 1, beds of the Cotabato Regional and Medical Center.
; Text: "increased from four hundred (600) beds to six hundred (600) beds".
; Encoded: old and new number of beds; an increase ends above where it starts. Assumed: the slip is in the text as published; which figure was meant is not decided.
(set-logic ALL)
(declare-const old Int) (declare-const new Int)

; the figures give no increase
; expect: unsat
(push 1)
(assert (and (= old 600) (= new 600) (> new old)))
(check-sat)
(pop 1)

; the words do
; expect: sat
(push 1)
(assert (and (= old 400) (= new 600) (> new old)))
(check-sat)
(pop 1)

; the two statements of the first number cannot both hold
; expect: unsat
(push 1)
(assert (and (= old 400) (= old 600)))
(check-sat)
(pop 1)

; with 600 at the end, an increase holds exactly for a start below 600
; expect: unsat
(push 1)
(assert (and (= new 600) (not (= (> new old) (< old 600)))))
(check-sat)
(pop 1)

; control: a target of 399 would fail with the words too
; expect: unsat
(push 1)
(assert (and (= old 400) (= new 399) (> new old)))
(check-sat)
(pop 1)
