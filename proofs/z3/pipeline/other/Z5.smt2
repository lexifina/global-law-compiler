; proof-id: pf-93e0dd9bf4e0
(set-logic ALL)
(declare-const p Int)
(declare-const s Int)
; a: 4000 registered, 11 seats
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (= p 4999) (= s 40) (< p 5000) (>= (* 100 s) 4000) (> s (* 2 11))))
(check-sat)
(get-value (p s))
(pop)
; b
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (= p 5001) (= s 100) (>= p 5001) (<= p 10000) (>= s 100)))
(check-sat)
(get-value (p s))
(pop)
; unlisted
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (not (or (< p 5000) (and (>= p 5001) (<= p 10000)) (and (>= p 10001) (<= p 50000)) (and (>= p 50001) (<= p 150000)) (and (>= p 150001) (<= p 300000)) (and (>= p 300001) (<= p 1000000))))))
(check-sat)
(get-value (p s))
(pop)
; other unlisted?
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (not (or (< p 5000) (and (>= p 5001) (<= p 10000)) (and (>= p 10001) (<= p 50000)) (and (>= p 50001) (<= p 150000)) (and (>= p 150001) (<= p 300000)) (and (>= p 300001) (<= p 1000000)))) (not (= p 5000))))
(check-sat)
(pop)
; can such a list qualify under g?
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (not (or (< p 5000) (and (>= p 5001) (<= p 10000)) (and (>= p 10001) (<= p 50000)) (and (>= p 50001) (<= p 150000)) (and (>= p 150001) (<= p 300000)) (and (>= p 300001) (<= p 1000000)))) (>= s 8000)))
(check-sat)
(pop)
; is 5001 also missed?
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (= p 5001) (not (or (< p 5000) (and (>= p 5001) (<= p 10000)) (and (>= p 10001) (<= p 50000)) (and (>= p 50001) (<= p 150000)) (and (>= p 150001) (<= p 300000)) (and (>= p 300001) (<= p 1000000))))))
(check-sat)
(pop)
; broken twin b starts at 5002
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) (<= s 4000)) (= p 5001) (not (or (< p 5000) (and (>= p 5002) (<= p 10000)) (and (>= p 10001) (<= p 50000)) (and (>= p 50001) (<= p 150000)) (and (>= p 150001) (<= p 300000)) (and (>= p 300001) (<= p 1000000))))))
(check-sat)
(get-value (p s))
(pop)
