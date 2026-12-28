; proof-id: pf-e20b0a175f07
; Kosovo: Ministry of Justice Regulation 01/2026 article 4(1.1) to (1.4), fixed fee of a bankruptcy administrator by the value of the estate.
; Text: "deri në ... (25,000) euro"; "nga ... (25,001) deri në ... (50,000) euro"; then 50,001 to 100,000 and above 100,000.
; Encoded: c the value in cents, ends included. Assumed: a value can have cents; the regulation read has no rounding rule. Read by the first author from the
; official listing.
; Held text: kosovo-law/rregullore/2026/121165/neni-004.md, with these words, read on 23 December 2026. All ten articles were read: none rounds the value.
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

; 2500050 has 0 row(s)
; expect: unsat
(push 1)
(assert (and (= c 2500050) (distinct rows 0)))
(check-sat)
(pop 1)

; no whole number of euros is without a fee
; expect: unsat
(push 1)
(assert (and (or (< 2500000 c 2500100) (< 5000000 c 5000100)) (not (not (= (mod c 100) 0)))))
(check-sat)
(pop 1)

; the values without a fee are 99 cents after each of the two limits
; expect: unsat
(push 1)
(assert (not (= (or (< 2500000 c 2500100) (< 5000000 c 5000100)) (or (<= 1 (- c 2500000) 99) (<= 1 (- c 5000000) 99)))))
(check-sat)
(pop 1)

; control: the second band from 25,002
; expect: sat
(push 1)
(assert (and (> c 0) (not (or (< 2500000 c 2500100) (< 5000000 c 5000100))) (distinct (+ (ite (<= c 2500000) 1 0) (ite (<= 2500200 c 5000000) 1 0) (ite (<= 5000100 c 10000000) 1 0) (ite (> c 10000000) 1 0)) 1)))
(check-sat)
(pop 1)
