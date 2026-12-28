; proof-id: pf-ad4b397e9e61
; Colombia: Ley 1242 of 2008 article 4, smaller and larger river vessels.
; Text: "capacidad transportadora inferior a 25 toneladas"; "superior a 25 toneladas"; vessels with an outboard or semi-outboard motor count as smaller.
; Encoded: t the rated capacity in tonnes, any fraction. Assumed: no outboard motor; the outboard clause is asked separately.
; The same test around the limit.
(set-logic ALL)
(declare-const t Real)
(define-fun rows () Int (+ (ite (< t 25) 1 0) (ite (> t 25) 1 0)))

; a capacity of exactly 25 tonnes is neither
; expect: sat
(push 1)
(assert (and (> t 0) (= rows 0)))
(check-sat)
(pop 1)

; and only there: 0 row(s) exactly in that case, one row otherwise
; expect: unsat
(push 1)
(assert (and (> t 0) (not (= rows (ite (= t 25) 0 1)))))
(check-sat)
(pop 1)

; 24 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= t 24) (distinct rows 1)))
(check-sat)
(pop 1)

; 25 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= t 25) (distinct rows 0)))
(check-sat)
(pop 1)

; 26 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= t 26) (distinct rows 1)))
(check-sat)
(pop 1)

; 24.99 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= t 24.99) (distinct rows 1)))
(check-sat)
(pop 1)

; 25.01 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= t 25.01) (distinct rows 1)))
(check-sat)
(pop 1)

; control: smaller only below 24
; expect: sat
(push 1)
(assert (and (> t 0) (not (= t 25)) (distinct (+ (ite (< t 24) 1 0) (ite (> t 25) 1 0)) 1)))
(check-sat)
(pop 1)
