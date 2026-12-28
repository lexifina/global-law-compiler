; proof-id: pf-72f473fad56c
; Colombia: Ley 1242 of 2008 article 4, smaller and larger river vessels.
; Text: "capacidad transportadora inferior a 25 toneladas"; "superior a 25 toneladas"; vessels with an outboard or semi-outboard motor count as smaller.
; Encoded: t the rated capacity in tonnes, any fraction. Assumed: no outboard motor; the outboard clause is asked separately.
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

; with the outboard clause a vessel is in no class exactly at 25 tonnes without such a motor
; expect: unsat
(push 1)
(assert (and (> t 0) (not (forall ((o Bool)) (= (and (not (or (< t 25) o)) (not (> t 25))) (and (= t 25) (not o)))))))
(check-sat)
(pop 1)

; that clause makes an outboard vessel above 25 tonnes both smaller and larger
; expect: sat
(push 1)
(assert (exists ((o Bool)) (and o (or (< t 25) o) (> t 25))))
(check-sat)
(pop 1)

; control: larger only above 26
; expect: sat
(push 1)
(assert (and (> t 0) (not (= t 25)) (distinct (+ (ite (< t 25) 1 0) (ite (> t 26) 1 0)) 1)))
(check-sat)
(pop 1)
