; proof-id: pf-75b91dc68930
; Slovakia: constitution article 74(2) and Act 180/2014 section 43, age for the National Council.
; Text: "dosiahol vek 21 rokov"; "najneskôr v deň konania volieb dovŕši 21 rokov".
; Encoded: x completed years, the act and the constitution each a least age. Assumed: every other condition is met, no birthday between the days used.
(set-logic ALL)
(declare-const x Int) (declare-const c Int) (declare-const a Int)

; both ages are 21: whoever passes one test passes the other (trivial control: a figure against itself; the theorem is the third question)
; expect: unsat
(push 1)
(assert (and (= c 21) (= a 21) (not (= (>= x c) (>= x a)))))
(check-sat)
(pop 1)

; 21 itself passes both, so the claim is not empty
; expect: sat
(push 1)
(assert (and (= x 21) (= c 21) (= a 21) (>= x c) (>= x a)))
(check-sat)
(pop 1)

; any two ages: someone passes one test and not the other exactly when the ages differ
; expect: unsat
(push 1)
(assert (not (= (exists ((y Int)) (xor (>= y c) (>= y a))) (distinct c a))))
(check-sat)
(pop 1)

; control: an act that said 22 would part them
; expect: sat
(push 1)
(assert (and (= c 21) (= a 22) (xor (>= x c) (>= x a))))
(check-sat)
(pop 1)
