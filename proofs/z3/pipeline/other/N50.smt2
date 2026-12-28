; proof-id: pf-56cc3d240585
; United States: Constitution article I section 2 and Arkansas Amendment 73 section 3(a), candidates for the House of Representatives.
; Text: the Constitution asks for age 25, seven years a citizen and residence; the amendment bars "any person having been elected to three or more terms"
; from the ballot, not from office: a write-in vote stays possible.
; Encoded: x terms already won; the federal conditions are met. Decided: U.S. Term Limits v. Thornton, 514 U.S. 779 (1995); this file only shows who the bar reaches.
(set-logic ALL)
(declare-const x Int) (declare-const m Int)

; (trivial control: numbers have no upper end) for every bar m some term count x >= 0 is kept out
; expect: unsat
(push 1)
(assert (not (exists ((y Int)) (and (>= y 0) (>= y m)))))
(check-sat)
(pop 1)

; with three terms those kept out are exactly those with 3 or more
; expect: unsat
(push 1)
(assert (and (= m 3) (>= x 0) (not (= (>= x m) (not (or (= x 0) (= x 1) (= x 2)))))))
(check-sat)
(pop 1)

; someone is kept out
; expect: sat
(push 1)
(assert (and (= m 3) (= x 3) (>= x m)))
(check-sat)
(pop 1)

; control: two terms are not enough
; expect: unsat
(push 1)
(assert (and (= m 3) (= x 2) (>= x m)))
(check-sat)
(pop 1)
