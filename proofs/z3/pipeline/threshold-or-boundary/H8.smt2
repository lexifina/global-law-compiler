; proof-id: pf-ab7dda782ef7
; Kosovo: Ministry of Justice Regulation 01/2026 article 4(1.1) to (1.4), fixed fee of a bankruptcy administrator by the value of the estate.
; Text: "deri në ... (25,000) euro"; "nga ... (25,001) deri në ... (50,000) euro"; then 50,001 to 100,000 and above 100,000.
; Encoded: c the value in cents, ends included. Assumed: a value can have cents; the regulation read has no rounding rule. Read by the first author from the
; official listing.
; Held text: kosovo-law/rregullore/2026/121165/neni-004.md, with these words, read on 23 December 2026. All ten articles were read: none rounds the value.
; The same table, tested at both ends of every band.
(set-logic ALL)
(declare-const c Int)
(define-fun rows () Int (+ (ite (<= c 2500000) 1 0) (ite (<= 2500100 c 5000000) 1 0) (ite (<= 5000100 c 10000000) 1 0) (ite (> c 10000000) 1 0)))

; some values with cents have no fee
; expect: sat
(push 1)
(assert (and (> c 0) (= rows 0)))
(check-sat)
(pop 1)

; and only there: 0 row(s) exactly in that case, one row otherwise
; expect: unsat
(push 1)
(assert (and (> c 0) (not (= rows (ite (or (< 2500000 c 2500100) (< 5000000 c 5000100)) 0 1)))))
(check-sat)
(pop 1)

; 2499999 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 2499999) (distinct rows 1)))
(check-sat)
(pop 1)

; 2500000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 2500000) (distinct rows 1)))
(check-sat)
(pop 1)

; 2500001 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= c 2500001) (distinct rows 0)))
(check-sat)
(pop 1)

; 2500099 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= c 2500099) (distinct rows 0)))
(check-sat)
(pop 1)

; 2500100 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 2500100) (distinct rows 1)))
(check-sat)
(pop 1)

; 5000000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 5000000) (distinct rows 1)))
(check-sat)
(pop 1)

; 5000001 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= c 5000001) (distinct rows 0)))
(check-sat)
(pop 1)

; 5000099 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= c 5000099) (distinct rows 0)))
(check-sat)
(pop 1)

; 5000100 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 5000100) (distinct rows 1)))
(check-sat)
(pop 1)

; 10000000 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 10000000) (distinct rows 1)))
(check-sat)
(pop 1)

; 10000001 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= c 10000001) (distinct rows 1)))
(check-sat)
(pop 1)

; no whole number of euros is without a fee
; expect: unsat
(push 1)
(assert (and (or (< 2500000 c 2500100) (< 5000000 c 5000100)) (not (not (= (mod c 100) 0)))))
(check-sat)
(pop 1)

; control: the third band from 50,002
; expect: sat
(push 1)
(assert (and (> c 0) (not (or (< 2500000 c 2500100) (< 5000000 c 5000100))) (distinct (+ (ite (<= c 2500000) 1 0) (ite (<= 2500100 c 5000000) 1 0) (ite (<= 5000200 c 10000000) 1 0) (ite (> c 10000000) 1 0)) 1)))
(check-sat)
(pop 1)
