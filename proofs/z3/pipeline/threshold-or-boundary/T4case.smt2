; proof-id: pf-264a3019d7d0
; Brazil and Argentina: the minimum working age before and after the change that raised it (dates of ILO Convention 138 article 2(3)).
; Text: Brazil, constitution article 7 XXXIII, 14 years in 1988 and 16 since amendment 20 of 1998; Argentina, Ley 26.390 article 23, 15 years until 25 May 2010
; and 16 after. Encoded: early and late minimum. The question is who may be hired before the change and not after it.
(set-logic ALL)
(declare-const age Int) (declare-const early Int) (declare-const late Int)

; any two minimums: those affected are exactly the ages from the early one up to, not including, the late one
; expect: unsat
(push 1)
(assert (not (= (and (>= age early) (< age late)) (<= early age (- late 1)))))
(check-sat)
(pop 1)

; and there are some exactly when the minimum rose
; expect: unsat
(push 1)
(assert (not (= (exists ((y Int)) (and (>= y early) (< y late))) (< early late))))
(check-sat)
(pop 1)

; Brazil: 14 and 15
; expect: unsat
(push 1)
(assert (not (= (and (>= age 14) (not (>= age 16))) (or (= age 14) (= age 15)))))
(check-sat)
(pop 1)

; Argentina: 15 only
; expect: unsat
(push 1)
(assert (not (= (and (>= age 15) (not (>= age 16))) (= age 15))))
(check-sat)
(pop 1)

; Brazil before 1998 stood below 15
; expect: sat
(push 1)
(assert (and (>= age 14) (< age 15)))
(check-sat)
(pop 1)

; Argentina never did
; expect: unsat
(push 1)
(assert (and (>= age 15) (< age 15)))
(check-sat)
(pop 1)

; control: nobody is affected without a rise
; expect: unsat
(push 1)
(assert (and (= early 16) (= late 16) (>= age early) (< age late)))
(check-sat)
(pop 1)
