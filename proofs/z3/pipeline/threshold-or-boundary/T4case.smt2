; proof-id: pf-264a3019d7d0
; BR original 13 early
(reset)
(declare-const age Int)
(assert (and (= age 13) (>= age 14)))
(check-sat)
; BR original 13 after
(reset)
(declare-const age Int)
(assert (and (= age 13) (>= age 16)))
(check-sat)
; BR original 14 early
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 14)))
(check-sat)
; BR original 14 after
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 16)))
(check-sat)
; BR original 15 early
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 14)))
(check-sat)
; BR original 15 after
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 16)))
(check-sat)
; BR original 16 early
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 14)))
(check-sat)
; BR original 16 after
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 16)))
(check-sat)
; BR original 17 early
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 14)))
(check-sat)
; BR original 17 after
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 16)))
(check-sat)
; AR transition 13 early
(reset)
(declare-const age Int)
(assert (and (= age 13) (>= age 15)))
(check-sat)
; AR transition 13 after
(reset)
(declare-const age Int)
(assert (and (= age 13) (>= age 16)))
(check-sat)
; AR transition 14 early
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 15)))
(check-sat)
; AR transition 14 after
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 16)))
(check-sat)
; AR transition 15 early
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 15)))
(check-sat)
; AR transition 15 after
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 16)))
(check-sat)
; AR transition 16 early
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 15)))
(check-sat)
; AR transition 16 after
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 16)))
(check-sat)
; AR transition 17 early
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 15)))
(check-sat)
; AR transition 17 after
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 16)))
(check-sat)
