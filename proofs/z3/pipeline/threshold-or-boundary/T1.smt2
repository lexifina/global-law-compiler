; proof-id: pf-103c990d2c82
; min 16 age None
(reset)
(declare-const age Int)
(assert (and (>= age 16) (< age 15) true))
(check-sat)
; min 16 age 13
(reset)
(declare-const age Int)
(assert (and (>= age 16) (< age 15) (= age 13)))
(check-sat)
; min 16 age 14
(reset)
(declare-const age Int)
(assert (and (>= age 16) (< age 15) (= age 14)))
(check-sat)
; min 16 age 15
(reset)
(declare-const age Int)
(assert (and (>= age 16) (< age 15) (= age 15)))
(check-sat)
; min 16 age 16
(reset)
(declare-const age Int)
(assert (and (>= age 16) (< age 15) (= age 16)))
(check-sat)
; min 16 age 17
(reset)
(declare-const age Int)
(assert (and (>= age 16) (< age 15) (= age 17)))
(check-sat)
; min 14 age None
(reset)
(declare-const age Int)
(assert (and (>= age 14) (< age 15) true))
(check-sat)
; min 14 age 13
(reset)
(declare-const age Int)
(assert (and (>= age 14) (< age 15) (= age 13)))
(check-sat)
; min 14 age 14
(reset)
(declare-const age Int)
(assert (and (>= age 14) (< age 15) (= age 14)))
(check-sat)
; min 14 age 15
(reset)
(declare-const age Int)
(assert (and (>= age 14) (< age 15) (= age 15)))
(check-sat)
; min 14 age 16
(reset)
(declare-const age Int)
(assert (and (>= age 14) (< age 15) (= age 16)))
(check-sat)
; min 14 age 17
(reset)
(declare-const age Int)
(assert (and (>= age 14) (< age 15) (= age 17)))
(check-sat)
