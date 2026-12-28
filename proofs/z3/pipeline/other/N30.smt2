; proof-id: pf-02e9000cfe31
; Czechia: constitution article 19(2) and Act 247/1995 section 57, age for the Senate.
; Text: "dosáhl věku 40 let"; "alespoň ve druhý den voleb dosáhl věku nejméně 40 let".
; Encoded: x completed years, the act and the constitution each a least age. Assumed: every other condition is met, no birthday between the days used.
(set-logic ALL)
(declare-const x Int) (declare-const c Int) (declare-const a Int)

; both ages are 40: whoever passes one test passes the other (trivial control: a figure against itself; the theorem is the third question)
; expect: unsat
(push 1)
(assert (and (= c 40) (= a 40) (not (= (>= x c) (>= x a)))))
(check-sat)
(pop 1)

; 40 itself passes both, so the claim is not empty
; expect: sat
(push 1)
(assert (and (= x 40) (= c 40) (= a 40) (>= x c) (>= x a)))
(check-sat)
(pop 1)

; any two ages: someone passes one test and not the other exactly when the ages differ
; expect: unsat
(push 1)
(assert (not (= (exists ((y Int)) (xor (>= y c) (>= y a))) (distinct c a))))
(check-sat)
(pop 1)

; control: an act that said 41 would part them
; expect: sat
(push 1)
(assert (and (= c 40) (= a 41) (xor (>= x c) (>= x a))))
(check-sat)
(pop 1)
