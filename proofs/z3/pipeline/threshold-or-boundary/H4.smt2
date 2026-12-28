; proof-id: pf-7b8c21aaf782
; Philippines: Republic Act 11391 section 1, beds of the Cotabato Regional and Medical Center.
; Text: "increased from four hundred (600) beds to six hundred (600) beds".
; Encoded: old and new number of beds; an increase ends above where it starts. Assumed: the slip is in the text as published; which figure was meant is not decided.
; The target figure at the values around both starts.
(set-logic ALL)
(declare-const old Int) (declare-const new Int)

; a target of 399: no increase from either
; expect: unsat
(push 1)
(assert (and (= new 399) (distinct (+ (ite (> new 600) 1 0) (ite (> new 400) 2 0)) 0)))
(check-sat)
(pop 1)

; a target of 400: none
; expect: unsat
(push 1)
(assert (and (= new 400) (distinct (+ (ite (> new 600) 1 0) (ite (> new 400) 2 0)) 0)))
(check-sat)
(pop 1)

; a target of 401: from 400 only
; expect: unsat
(push 1)
(assert (and (= new 401) (distinct (+ (ite (> new 600) 1 0) (ite (> new 400) 2 0)) 2)))
(check-sat)
(pop 1)

; a target of 599: from 400 only
; expect: unsat
(push 1)
(assert (and (= new 599) (distinct (+ (ite (> new 600) 1 0) (ite (> new 400) 2 0)) 2)))
(check-sat)
(pop 1)

; a target of 600: from 400 only
; expect: unsat
(push 1)
(assert (and (= new 600) (distinct (+ (ite (> new 600) 1 0) (ite (> new 400) 2 0)) 2)))
(check-sat)
(pop 1)

; a target of 601: from both
; expect: unsat
(push 1)
(assert (and (= new 601) (distinct (+ (ite (> new 600) 1 0) (ite (> new 400) 2 0)) 3)))
(check-sat)
(pop 1)

; the figures give no increase
; expect: unsat
(push 1)
(assert (and (= old 600) (= new 600) (> new old)))
(check-sat)
(pop 1)

; control: a target of 601 is an increase from 600
; expect: sat
(push 1)
(assert (and (= old 600) (= new 601) (> new old)))
(check-sat)
(pop 1)
