; proof-id: pf-ad4b397e9e61
(set-logic ALL)
(declare-const v Real)
; premises only
(push)
(assert (> v 0))
(check-sat)
(get-value (v))
(pop)
; 24 -> [0]
(push)
(assert (and (> v 0) (= v 24) (< v 25) (not (> v 25))))
(check-sat)
(get-value (v))
(pop)
; 25 -> []
(push)
(assert (and (> v 0) (= v 25) (not (< v 25)) (not (> v 25))))
(check-sat)
(get-value (v))
(pop)
; 26 -> [1]
(push)
(assert (and (> v 0) (= v 26) (not (< v 25)) (> v 25)))
(check-sat)
(get-value (v))
(pop)
; limit removed
(push)
(assert (and (< v 25) (= v (- 1))))
(check-sat)
(get-value (v))
(pop)
