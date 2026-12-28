; proof-id: pf-9fcfd08204e7
; United States: 29 U.S.C. 206(a)(1)(C) and Georgia Code 34-4-3(a), (c), minimum wage.
; Text: "$7.25 an hour"; "not less than $5.15 per hour"; the Georgia chapter "shall not apply to any employer who is subject to the minimum wage provisions of
; any act of Congress as to employees covered thereby if such act of Congress provides for a minimum wage which is greater than" the Georgia one.
; Encoded: x cents an hour, f and g the federal and state floors, covered = the federal minimum applies to the employee.
; Corrected 23 December 2026: the condition at the end of the quotation was missing. For the figures as they are it is met, so the answer is the same.
; Held text: united-states-georgia-law, code title 34, section 34-4-3(a) and (c), with these words.
(set-logic ALL)
(declare-const x Int) (declare-const covered Bool) (declare-const f Int) (declare-const g Int)
(define-fun applies () Bool (not (and covered (> f g))))

; no covered employee has the lower state floor as a second rule
; expect: unsat
(push 1)
(assert (and (= f 725) (= g 515) covered applies (<= g x) (< x f)))
(check-sat)
(pop 1)

; an employee outside the federal act does have it
; expect: sat
(push 1)
(assert (and (= f 725) (= g 515) (not covered) applies (<= g x) (< x f)))
(check-sat)
(pop 1)

; for any two floors, a covered employee has both rules exactly when the federal floor is not the higher one
; expect: unsat
(push 1)
(assert (and covered (not (= applies (<= f g)))))
(check-sat)
(pop 1)

; so for any two floors no wage is ever allowed by the state floor and too low for the federal one while both apply
; expect: unsat
(push 1)
(assert (and covered applies (>= x g) (< x f)))
(check-sat)
(pop 1)

; and the floor that binds a covered employee is always the higher of the two
; expect: unsat
(push 1)
(assert (and covered (not (= (and (>= x f) (=> applies (>= x g))) (>= x (ite (> f g) f g))))))
(check-sat)
(pop 1)

; control: without the exception the lower floor overlaps
; expect: sat
(push 1)
(assert (and (= f 725) (= g 515) covered (<= g x) (< x f)))
(check-sat)
(pop 1)

; control: with the condition left out, a higher state floor would be lost to covered employees
; expect: sat
(push 1)
(assert (and covered (> g f) (distinct applies (not covered))))
(check-sat)
(pop 1)
