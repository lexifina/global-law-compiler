; proof-id: pf-84edc7afecbe
; ILO Convention 138 article 2(1) and (3): the minimum a state declares, against the minimum in its own act.
; Encoded: declared and own, two least ages; a hire that passes the act and not the declaration breaks the declaration. Assumed: ordinary work.
(set-logic ALL)
(declare-const age Int) (declare-const declared Int) (declare-const own Int)

; no hire breaks the declaration exactly when the act sets at least the declared age
; expect: unsat
(push 1)
(assert (not (= (forall ((y Int)) (=> (>= y own) (>= y declared))) (>= own declared))))
(check-sat)
(pop 1)

; declared 16, act 16: none (trivial control: a figure against itself)
; expect: unsat
(push 1)
(assert (and (>= age 16) (< age 16)))
(check-sat)
(pop 1)

; declared 15, act 15: none (trivial control: a figure against itself)
; expect: unsat
(push 1)
(assert (and (>= age 15) (< age 15)))
(check-sat)
(pop 1)

; a stricter act is no breach
; expect: unsat
(push 1)
(assert (and (= declared 15) (= own 16) (>= age own) (< age declared)))
(check-sat)
(pop 1)

; control: declared 16, act 15
; expect: sat
(push 1)
(assert (and (= declared 16) (= own 15) (>= age own) (< age declared)))
(check-sat)
(pop 1)
