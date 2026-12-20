; proof-id: pf-3703f3ed99cb
(set-logic ALL)
(declare-const p Int)
(declare-const s Int)
; roll ceiling removed
(push)
(assert (and (and (<= 4000 p) (<= p 1000000) (<= 0 s) true) (not (or (< p 5000) (and (>= p 5001) (<= p 10000)) (and (>= p 10001) (<= p 50000)) (and (>= p 50001) (<= p 150000)) (and (>= p 150001) (<= p 300000)) (and (>= p 300001) (<= p 1000000)))) (>= s 8000)))
(check-sat)
(get-value (p s))
(pop)
