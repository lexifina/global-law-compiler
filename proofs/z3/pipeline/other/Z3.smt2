; proof-id: pf-e4c8579ab861
(set-logic ALL)
(declare-const m Real)
; ordinary two-month case
(push)
(assert (and (= m 2) (<= m 3) (not (and (>= m 3) (<= m 6))) (not (> m 6))))
(check-sat)
(get-value (m))
(pop)
; two different base fees
(push)
(assert (and (> m 0) (or (and (<= m 3) (and (>= m 3) (<= m 6))) (and (<= m 3) (> m 6)) (and (and (>= m 3) (<= m 6)) (> m 6)))))
(check-sat)
(get-value (m))
(pop)
; anywhere else?
(push)
(assert (and (not (= m 3)) (and (> m 0) (or (and (<= m 3) (and (>= m 3) (<= m 6))) (and (<= m 3) (> m 6)) (and (and (>= m 3) (<= m 6)) (> m 6))))))
(check-sat)
(pop)
; coverage
(push)
(assert (and (> m 0) (not (or (<= m 3) (and (>= m 3) (<= m 6)) (> m 6)))))
(check-sat)
(pop)
; strict reading of up to
(push)
(assert (and (> m 0) (or (and (< m 3) (and (>= m 3) (<= m 6))) (and (< m 3) (> m 6)) (and (and (>= m 3) (<= m 6)) (> m 6)))))
(check-sat)
(pop)
; broken twin: start second at two, now also clashes at two
(push)
(assert (and (= m 2) (and (> m 0) (or (and (<= m 3) (and (>= m 2) (<= m 6))) (and (<= m 3) (> m 6)) (and (and (>= m 2) (<= m 6)) (> m 6))))))
(check-sat)
(get-value (m))
(pop)
