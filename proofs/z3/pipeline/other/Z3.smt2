; proof-id: pf-e4c8579ab861
; Kosovo: Ministry of Justice Regulation 01/2026 article 7(2.1) to (2.3), fixed fee of a monitor by the length of the case.
; Text: "deri në tre (3) muaj" 500 euros; "nga tre (3) deri në gjashtë (6) muaj" 1,000; "mbi gjashtë (6) muaj" 1,500.
; Encoded: m months, any fraction. Assumed: "deri në" and "nga" both include the end; if one of them does not, the two fees at three months fall away.
; Read by the first author from the official listing.
; Held text: kosovo-law/rregullore/2026/121165/neni-007.md, with these words, read on 23 December 2026. No other article of the regulation settles the point.
(set-logic ALL)
(declare-const m Real)
(define-fun rows () Int (+ (ite (<= m 3) 1 0) (ite (<= 3 m 6) 1 0) (ite (> m 6) 1 0)))

; two fees apply at three months
; expect: sat
(push 1)
(assert (and (> m 0) (= rows 2)))
(check-sat)
(pop 1)

; and only there: 2 row(s) exactly in that case, one row otherwise
; expect: unsat
(push 1)
(assert (and (> m 0) (not (= rows (ite (= m 3) 2 1)))))
(check-sat)
(pop 1)

; 2 has 1 row(s)
; expect: unsat
(push 1)
(assert (and (= m 2) (distinct rows 1)))
(check-sat)
(pop 1)

; read without the end point, "up to three" leaves one fee everywhere
; expect: unsat
(push 1)
(assert (and (> m 0) (distinct (+ (ite (< m 3) 1 0) (ite (<= 3 m 6) 1 0) (ite (> m 6) 1 0)) 1)))
(check-sat)
(pop 1)

; control: the second band from two months
; expect: sat
(push 1)
(assert (and (> m 0) (not (= m 3)) (distinct (+ (ite (<= m 3) 1 0) (ite (<= 2 m 6) 1 0) (ite (> m 6) 1 0)) 1)))
(check-sat)
(pop 1)
