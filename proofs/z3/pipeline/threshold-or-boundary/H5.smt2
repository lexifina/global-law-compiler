; proof-id: pf-4defa4f5656c
; Spain: Ley Orgánica 5/1985 article 187.3, signatures a group of voters needs for a municipal list.
; Text: "menos de 5.000 habitantes"; "entre 5.001 y 10.000"; ...; "g) En los demás casos al menos 8.000 firmas".
; Encoded: p residents in whole numbers, one row per printed band a) to f). 
; The table by itself, value by value; the signatures are in ../other/Z5.smt2.
(set-logic ALL)
(declare-const p Int)
(define-fun rows () Int (+ (ite (< p 5000) 1 0) (ite (<= 5001 p 10000) 1 0) (ite (<= 10001 p 50000) 1 0) (ite (<= 50001 p 150000) 1 0) (ite (<= 150001 p 300000) 1 0) (ite (<= 300001 p 1000000) 1 0)))

; a town of exactly 5,000 is in no printed band
; expect: sat
(push 1)
(assert (and (<= 0 p 1000000) (= rows 0)))
(check-sat)
(pop 1)

; and only there: 0 row(s) exactly in that case, one row otherwise
; expect: unsat
(push 1)
(assert (and (<= 0 p 1000000) (not (= rows (ite (= p 5000) 0 1)))))
(check-sat)
(pop 1)

; 4000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 4000) (distinct rows 1)))
(check-sat)
(pop 1)

; 4999 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 4999) (distinct rows 1)))
(check-sat)
(pop 1)

; 5000 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= p 5000) (distinct rows 0)))
(check-sat)
(pop 1)

; 5001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 5001) (distinct rows 1)))
(check-sat)
(pop 1)

; 10000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 10000) (distinct rows 1)))
(check-sat)
(pop 1)

; 10001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 10001) (distinct rows 1)))
(check-sat)
(pop 1)

; 50001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 50001) (distinct rows 1)))
(check-sat)
(pop 1)

; 150001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 150001) (distinct rows 1)))
(check-sat)
(pop 1)

; 300001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 300001) (distinct rows 1)))
(check-sat)
(pop 1)

; 1000000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= p 1000000) (distinct rows 1)))
(check-sat)
(pop 1)

; control: b) from 5,002
; expect: sat
(push 1)
(assert (and (<= 0 p 1000000) (not (= p 5000)) (distinct (+ (ite (< p 5000) 1 0) (ite (<= 5002 p 10000) 1 0) (ite (<= 10001 p 50000) 1 0) (ite (<= 50001 p 150000) 1 0) (ite (<= 150001 p 300000) 1 0) (ite (<= 300001 p 1000000) 1 0)) 1)))
(check-sat)
(pop 1)
