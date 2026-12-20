; proof-id: pf-84edc7afecbe
; min 16 age None local
(reset)
(declare-const age Int)
(assert (and true (>= age 16)))
(check-sat)
; min 16 age None declared
(reset)
(declare-const age Int)
(assert (and true (>= age 16)))
(check-sat)
; min 16 age None difference
(reset)
(declare-const age Int)
(assert (and true (and (>= age 16) (< age 16))))
(check-sat)
; min 16 age 14 local
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 16)))
(check-sat)
; min 16 age 14 declared
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 16)))
(check-sat)
; min 16 age 14 difference
(reset)
(declare-const age Int)
(assert (and (= age 14) (and (>= age 16) (< age 16))))
(check-sat)
; min 16 age 15 local
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 16)))
(check-sat)
; min 16 age 15 declared
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 16)))
(check-sat)
; min 16 age 15 difference
(reset)
(declare-const age Int)
(assert (and (= age 15) (and (>= age 16) (< age 16))))
(check-sat)
; min 16 age 16 local
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 16)))
(check-sat)
; min 16 age 16 declared
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 16)))
(check-sat)
; min 16 age 16 difference
(reset)
(declare-const age Int)
(assert (and (= age 16) (and (>= age 16) (< age 16))))
(check-sat)
; min 16 age 17 local
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 16)))
(check-sat)
; min 16 age 17 declared
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 16)))
(check-sat)
; min 16 age 17 difference
(reset)
(declare-const age Int)
(assert (and (= age 17) (and (>= age 16) (< age 16))))
(check-sat)
; min 15 age None local
(reset)
(declare-const age Int)
(assert (and true (>= age 15)))
(check-sat)
; min 15 age None declared
(reset)
(declare-const age Int)
(assert (and true (>= age 16)))
(check-sat)
; min 15 age None difference
(reset)
(declare-const age Int)
(assert (and true (and (>= age 15) (< age 16))))
(check-sat)
; min 15 age 14 local
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 15)))
(check-sat)
; min 15 age 14 declared
(reset)
(declare-const age Int)
(assert (and (= age 14) (>= age 16)))
(check-sat)
; min 15 age 14 difference
(reset)
(declare-const age Int)
(assert (and (= age 14) (and (>= age 15) (< age 16))))
(check-sat)
; min 15 age 15 local
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 15)))
(check-sat)
; min 15 age 15 declared
(reset)
(declare-const age Int)
(assert (and (= age 15) (>= age 16)))
(check-sat)
; min 15 age 15 difference
(reset)
(declare-const age Int)
(assert (and (= age 15) (and (>= age 15) (< age 16))))
(check-sat)
; min 15 age 16 local
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 15)))
(check-sat)
; min 15 age 16 declared
(reset)
(declare-const age Int)
(assert (and (= age 16) (>= age 16)))
(check-sat)
; min 15 age 16 difference
(reset)
(declare-const age Int)
(assert (and (= age 16) (and (>= age 15) (< age 16))))
(check-sat)
; min 15 age 17 local
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 15)))
(check-sat)
; min 15 age 17 declared
(reset)
(declare-const age Int)
(assert (and (= age 17) (>= age 16)))
(check-sat)
; min 15 age 17 difference
(reset)
(declare-const age Int)
(assert (and (= age 17) (and (>= age 15) (< age 16))))
(check-sat)
