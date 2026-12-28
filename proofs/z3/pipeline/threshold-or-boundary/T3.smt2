; proof-id: pf-1c5112ab8212
; ILO Convention 138 article 2(3) and Argentina, Ley 26.390 article 7 (Ley 20.744 article 189), minimum age for ordinary work.
; Text: "shall not be less than 15 years"; "personas menores de dieciséis (16) años en cualquier tipo de actividad".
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
