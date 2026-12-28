; proof-id: pf-3f7262a9b61d
; Japan: Civil Code article 4 and Juvenile Act articles 2(1) and 62(1), adult and juvenile.
; Text: majority at 18 (年齢十八歳をもって、成年とする); a juvenile is a person under 20 (二十歳に満たない者); "specified juvenile" is a juvenile of 18 or over.
; Encoded: age in completed years. The overlap is intended: the act names it.
(set-logic ALL)
(declare-const age Int) (declare-const a Int) (declare-const j Int)

; someone is an adult and a juvenile
; expect: sat
(push 1)
(assert (and (>= age 18) (< age 20)))
(check-sat)
(pop 1)

; exactly at 18 and 19
; expect: unsat
(push 1)
(assert (not (= (and (>= age 18) (< age 20)) (or (= age 18) (= age 19)))))
(check-sat)
(pop 1)

; nobody is neither
; expect: unsat
(push 1)
(assert (not (or (>= age 18) (< age 20))))
(check-sat)
(pop 1)

; any majority a and limit j: the overlap is empty exactly when a is at least j
; expect: unsat
(push 1)
(assert (not (= (exists ((y Int)) (and (>= y a) (< y j))) (< a j))))
(check-sat)
(pop 1)

; control: majority at 20 leaves no overlap
; expect: unsat
(push 1)
(assert (and (>= age 20) (< age 20)))
(check-sat)
(pop 1)
