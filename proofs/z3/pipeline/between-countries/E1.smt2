; proof-id: pf-9a7df43b4bcc
; 1 local
(reset)
(declare-const loss Int)
(assert (and (= loss 1) (> loss 0)))
(check-sat)
; 1 EU
(reset)
(declare-const loss Int)
(assert (and (= loss 1) (> loss 500)))
(check-sat)
; 1 twin
(reset)
(declare-const loss Int)
(assert (and (= loss 1) (> loss 500)))
(check-sat)
; 499 local
(reset)
(declare-const loss Int)
(assert (and (= loss 499) (> loss 0)))
(check-sat)
; 499 EU
(reset)
(declare-const loss Int)
(assert (and (= loss 499) (> loss 500)))
(check-sat)
; 499 twin
(reset)
(declare-const loss Int)
(assert (and (= loss 499) (> loss 500)))
(check-sat)
; 500 local
(reset)
(declare-const loss Int)
(assert (and (= loss 500) (> loss 0)))
(check-sat)
; 500 EU
(reset)
(declare-const loss Int)
(assert (and (= loss 500) (> loss 500)))
(check-sat)
; 500 twin
(reset)
(declare-const loss Int)
(assert (and (= loss 500) (> loss 500)))
(check-sat)
; 501 local
(reset)
(declare-const loss Int)
(assert (and (= loss 501) (> loss 0)))
(check-sat)
; 501 EU
(reset)
(declare-const loss Int)
(assert (and (= loss 501) (> loss 500)))
(check-sat)
; 501 twin
(reset)
(declare-const loss Int)
(assert (and (= loss 501) (> loss 500)))
(check-sat)
; 600 local
(reset)
(declare-const loss Int)
(assert (and (= loss 600) (> loss 0)))
(check-sat)
; 600 EU
(reset)
(declare-const loss Int)
(assert (and (= loss 600) (> loss 500)))
(check-sat)
; 600 twin
(reset)
(declare-const loss Int)
(assert (and (= loss 600) (> loss 500)))
(check-sat)
; difference with minimum 0
(reset)
(declare-const loss Int)
(assert (and (> loss 0) (<= loss 500)))
(check-sat)
; difference with minimum 500
(reset)
(declare-const loss Int)
(assert (and (> loss 500) (<= loss 500)))
(check-sat)
