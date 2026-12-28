; proof-id: pf-2c519950a9aa
; Germany: Basic Law article 72(1), Civil Code section 556d(2), and the Berlin rent act of 2020 (MietenWoG Bln) section 3(1).
; Encoded: a state may do what the federal rent law hands to it. marks = naming tense housing areas (handed over), price = an independent price rule.
; Assumed: the federal rent law is otherwise complete, as decided in BVerfG 2 BvF 1/20 (25 March 2021); that holding is a premise here, not a result.
(set-logic ALL)
(declare-datatypes ((Act 0)) (((marks) (price))))
(declare-const x Act) (declare-fun granted (Act) Bool)

; the state did something outside the grant
; expect: sat
(push 1)
(assert (and (granted marks) (not (granted price)) (not (granted x))))
(check-sat)
(pop 1)

; and it is the price rule
; expect: unsat
(push 1)
(assert (and (granted marks) (not (granted price)) (not (granted x)) (not (= x price))))
(check-sat)
(pop 1)

; control: with both granted nothing is outside
; expect: unsat
(push 1)
(assert (and (granted marks) (granted price) (not (granted x))))
(check-sat)
(pop 1)
