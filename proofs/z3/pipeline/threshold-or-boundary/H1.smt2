; proof-id: pf-216369c49fc7
; Japan: Civil Code article 4 and Juvenile Act articles 2(1) and 62(1), adult and juvenile.
; Text: majority at 18 (年齢十八歳をもって、成年とする); a juvenile is a person under 20 (二十歳に満たない者); "specified juvenile" is a juvenile of 18 or over.
; Encoded: age in completed years. The overlap is intended: the act names it.
; The same rules at each age around the limits.
(set-logic ALL)
(declare-const age Int) (declare-const a Int) (declare-const j Int)

; 17: juvenile only
; expect: unsat
(push 1)
(assert (and (= age 17) (distinct (+ (ite (>= age 18) 1 0) (ite (< age 20) 2 0)) 2)))
(check-sat)
(pop 1)

; 18: both
; expect: unsat
(push 1)
(assert (and (= age 18) (distinct (+ (ite (>= age 18) 1 0) (ite (< age 20) 2 0)) 3)))
(check-sat)
(pop 1)

; 19: both
; expect: unsat
(push 1)
(assert (and (= age 19) (distinct (+ (ite (>= age 18) 1 0) (ite (< age 20) 2 0)) 3)))
(check-sat)
(pop 1)

; 20: adult only
; expect: unsat
(push 1)
(assert (and (= age 20) (distinct (+ (ite (>= age 18) 1 0) (ite (< age 20) 2 0)) 1)))
(check-sat)
(pop 1)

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

; control: with majority at 20 a person of 19 is not both
; expect: unsat
(push 1)
(assert (and (= age 19) (>= age 20) (< age 20)))
(check-sat)
(pop 1)
