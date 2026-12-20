; proof-id: pf-3f7262a9b61d
(set-logic ALL)
(declare-const age Int)
; possible age
(push)
(assert (= age 19))
(check-sat)
(get-value (age))
(pop)
; both labels
(push)
(assert (and (>= age 0) (>= age 18) (< age 20)))
(check-sat)
(get-value (age))
(pop)
; outside special class
(push)
(assert (and (and (>= age 0) (>= age 18) (< age 20)) (< age 18)))
(check-sat)
(pop)
; upper edge included?
(push)
(assert (and (and (>= age 0) (>= age 18) (< age 20)) (= age 20)))
(check-sat)
(pop)
; second year
(push)
(assert (and (and (>= age 0) (>= age 18) (< age 20)) (= age 19)))
(check-sat)
(get-value (age))
(pop)
; twin: civil majority starts at 20
(push)
(assert (and (>= age 0) (>= age 20) (< age 20)))
(check-sat)
(pop)
