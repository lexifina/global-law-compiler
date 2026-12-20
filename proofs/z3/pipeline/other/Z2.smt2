; proof-id: pf-bd63ca4faa98
(set-logic ALL)
(declare-const f Int)
; lower limit can be met
(push)
(assert (and (>= f 50000) (= f 50000)))
(check-sat)
(get-value (f))
(pop)
; figures
(push)
(assert (and (>= f 0) (>= f 50000) (<= f 10)))
(check-sat)
(pop)
; words
(push)
(assert (and (>= f 0) (>= f 50000) (<= f 10000000)))
(check-sat)
(get-value (f))
(pop)
; even fractions cannot help
(push)
(assert (exists ((r Real)) (and (>= r 50000) (<= r 10))))
(check-sat)
(pop)
; break words by dropping million
(push)
(assert (and (>= f 0) (>= f 50000) (<= f 10)))
(check-sat)
(pop)
