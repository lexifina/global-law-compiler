; proof-id: pf-bf6e40de7658
; Slovenia: constitution article 43 and National Assembly Elections Act article 7, voting age.
; Text: "dopolnil 18 let"; "na dan glasovanja že dopolnil osemnajst let".
; Encoded: x completed years, the act and the constitution each a least age. Assumed: every other condition is met, no birthday between the days used.
(set-logic ALL)
(declare-const x Int) (declare-const c Int) (declare-const a Int)

; both ages are 18: whoever passes one test passes the other (trivial control: a figure against itself; the theorem is the third question)
; expect: unsat
(push 1)
(assert (and (= c 18) (= a 18) (not (= (>= x c) (>= x a)))))
(check-sat)
(pop 1)

; 18 itself passes both, so the claim is not empty
; expect: sat
(push 1)
(assert (and (= x 18) (= c 18) (= a 18) (>= x c) (>= x a)))
(check-sat)
(pop 1)

; any two ages: someone passes one test and not the other exactly when the ages differ
; expect: unsat
(push 1)
(assert (not (= (exists ((y Int)) (xor (>= y c) (>= y a))) (distinct c a))))
(check-sat)
(pop 1)

; control: an act that said 19 would part them
; expect: sat
(push 1)
(assert (and (= c 18) (= a 19) (xor (>= x c) (>= x a))))
(check-sat)
(pop 1)
