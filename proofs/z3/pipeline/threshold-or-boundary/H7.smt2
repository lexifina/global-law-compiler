; proof-id: pf-4b853f87a8de
; Spain: Ley 7/1985 article 75 ter.1 a) to n), how many councillors may serve full time.
; Text: "población inferior a 1.000 habitantes"; "población comprendida entre 1.001 y 2.000 habitantes"; and so on.
; Encoded: p residents, one row per printed band up to a million, ends included. Assumed: an ordinary municipality, not Madrid or Barcelona or an island.
; The same table, tested at both ends of every band.
(set-logic ALL)
(declare-const p Int)
(define-fun rows () Int (+ (ite (<= 1 p 999) 1 0) (ite (<= 1001 p 2000) 1 0) (ite (<= 2001 p 3000) 1 0) (ite (<= 3001 p 10000) 1 0) (ite (<= 10001 p 15000) 1 0) (ite (<= 15001 p 20000) 1 0) (ite (<= 20001 p 35000) 1 0) (ite (<= 35001 p 50000) 1 0) (ite (<= 50001 p 100000) 1 0) (ite (<= 100001 p 300000) 1 0) (ite (<= 300001 p 500000) 1 0) (ite (<= 500001 p 700000) 1 0) (ite (<= 700001 p 1000000) 1 0)))

; a town of exactly 1,000 has no row
; expect: sat
(push 1)
(assert (and (<= 1 p 1000000) (= rows 0)))
(check-sat)
(pop 1)

; and only there: 0 row(s) exactly in that case, one row otherwise
; expect: unsat
(push 1)
(assert (and (<= 1 p 1000000) (not (= rows (ite (= p 1000) 0 1)))))
(check-sat)
(pop 1)

; 1 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 1) (distinct rows 1)))
(check-sat)
(pop 1)

; 999 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 999) (distinct rows 1)))
(check-sat)
(pop 1)

; 1000 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= p 1000) (distinct rows 0)))
(check-sat)
(pop 1)

; 1001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 1001) (distinct rows 1)))
(check-sat)
(pop 1)

; 2000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 2000) (distinct rows 1)))
(check-sat)
(pop 1)

; 2001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 2001) (distinct rows 1)))
(check-sat)
(pop 1)

; 3001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 3001) (distinct rows 1)))
(check-sat)
(pop 1)

; 10001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 10001) (distinct rows 1)))
(check-sat)
(pop 1)

; 15001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 15001) (distinct rows 1)))
(check-sat)
(pop 1)

; 20001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 20001) (distinct rows 1)))
(check-sat)
(pop 1)

; 35001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 35001) (distinct rows 1)))
(check-sat)
(pop 1)

; 50001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 50001) (distinct rows 1)))
(check-sat)
(pop 1)

; 100001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 100001) (distinct rows 1)))
(check-sat)
(pop 1)

; 300001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 300001) (distinct rows 1)))
(check-sat)
(pop 1)

; 500001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 500001) (distinct rows 1)))
(check-sat)
(pop 1)

; 700001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 700001) (distinct rows 1)))
(check-sat)
(pop 1)

; 1000000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 1000000) (distinct rows 1)))
(check-sat)
(pop 1)

; control: the last band from 700,002
; expect: sat
(push 1)
(assert (and (<= 1 p 1000000) (not (= p 1000)) (distinct (+ (ite (<= 1 p 999) 1 0) (ite (<= 1001 p 2000) 1 0) (ite (<= 2001 p 3000) 1 0) (ite (<= 3001 p 10000) 1 0) (ite (<= 10001 p 15000) 1 0) (ite (<= 15001 p 20000) 1 0) (ite (<= 20001 p 35000) 1 0) (ite (<= 35001 p 50000) 1 0) (ite (<= 50001 p 100000) 1 0) (ite (<= 100001 p 300000) 1 0) (ite (<= 300001 p 500000) 1 0) (ite (<= 500001 p 700000) 1 0) (ite (<= 700002 p 1000000) 1 0)) 1)))
(check-sat)
(pop 1)
