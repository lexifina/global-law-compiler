; proof-id: pf-cdd52129fb59
; ILO Convention 138 article 2(3) and Brazil, constitution article 7 XXXIII, minimum age for ordinary work.
; Text: "shall not be less than 15 years"; "qualquer trabalho a menores de dezesseis anos, salvo na condição de aprendiz, a partir de quatorze anos".
; Encoded: age in completed years, own = the national minimum. Assumed: ordinary daytime work, outside light work, training and family exceptions; one
; number is compared, not compliance with the convention.
(set-logic ALL)
(declare-const age Int) (declare-const own Int)

; nobody below 15 passes the national test
; expect: unsat
(push 1)
(assert (and (= own 16) (>= age own) (< age 15)))
(check-sat)
(pop 1)

; someone does pass it
; expect: sat
(push 1)
(assert (and (= own 16) (>= age own)))
(check-sat)
(pop 1)

; any national minimum: someone below 15 passes exactly when it is below 15
; expect: unsat
(push 1)
(assert (not (= (exists ((y Int)) (and (>= y own) (< y 15))) (< own 15))))
(check-sat)
(pop 1)

; control: a minimum of 14
; expect: sat
(push 1)
(assert (and (= own 14) (>= age own) (< age 15)))
(check-sat)
(pop 1)

; and it is the 14-year-old
; expect: unsat
(push 1)
(assert (and (= own 14) (>= age own) (< age 15) (distinct age 14)))
(check-sat)
(pop 1)
