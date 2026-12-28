; proof-id: pf-93e0dd9bf4e0
; Spain: Ley Orgánica 5/1985 article 187.3, signatures a group of voters needs for a municipal list.
; Text: "menos de 5.000 habitantes"; "entre 5.001 y 10.000"; ...; "g) En los demás casos al menos 8.000 firmas".
; Encoded: p residents in whole numbers, one row per printed band a) to f). r voters on the roll, s signatures.
; Assumed: "the other cases" of g) take in every town outside a) to f), so 5,000 as well as towns above a million; practice of the boards is not in the text.
(set-logic ALL)
(declare-const p Int) (declare-const s Int) (declare-const r Int)
(define-fun printed () Bool (or (< p 5000) (<= 5001 p 10000) (<= 10001 p 50000) (<= 50001 p 150000) (<= 150001 p 300000) (<= 300001 p 1000000)))

; the only town up to a million outside the bands has 5,000 residents
; expect: unsat
(push 1)
(assert (and (<= 0 p 1000000) (not (= (not printed) (= p 5000)))))
(check-sat)
(pop 1)

; a town of 5,000 with 4,000 voters cannot reach the 8,000 signatures of g)
; expect: unsat
(push 1)
(assert (and (<= 0 p 1000000) (not printed) (= r 4000) (<= 0 s r) (>= s 8000)))
(check-sat)
(pop 1)

; any roll r: a list is possible in a town outside the bands exactly when the roll holds 8,000 voters
; expect: unsat
(push 1)
(assert (and (<= 0 r) (not (= (exists ((t Int)) (and (<= 0 t r) (>= t 8000))) (>= r 8000)))))
(check-sat)
(pop 1)

; 5,001 is covered and 100 signatures are possible there
; expect: sat
(push 1)
(assert (and (= p 5001) printed (<= 0 s 4000) (>= s 100)))
(check-sat)
(pop 1)

; 4,999: one voter in a hundred and more than twice 11 seats is possible
; expect: sat
(push 1)
(assert (and (= p 4999) printed (<= 0 s 4000) (>= (* 100 s) 4000) (> s 22)))
(check-sat)
(pop 1)

; control: with b) from 5,002 the town of 5,001 falls out too
; expect: sat
(push 1)
(assert (and (= p 5001) (not (or (< p 5000) (<= 5002 p 10000)))))
(check-sat)
(pop 1)
