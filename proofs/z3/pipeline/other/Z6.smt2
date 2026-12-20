; proof-id: pf-72f473fad56c
(set-logic ALL)
(declare-const t Real)
(declare-const special Bool)
; normal two-year permit, no three-year class
(push)
(assert (and (= t 24) (not special) (< t 25) (not (> t 25))))
(check-sat)
(get-value (t special))
(pop)
; ordinary unclassified capacity
(push)
(assert (and (> t 0) (not (or (< t 25) special)) (not (> t 25))))
(check-sat)
(get-value (t special))
(pop)
; any other gap?
(push)
(assert (and (and (> t 0) (not (or (< t 25) special)) (not (> t 25))) (not (= t 25))))
(check-sat)
(pop)
; outboard or semi-outboard included at 25
(push)
(assert (and (and (> t 0) (not (or (< t 25) special)) (not (> t 25))) special))
(check-sat)
(pop)
; 25.5 usually covered
(push)
(assert (and (and (> t 0) (not (or (< t 25) special)) (not (> t 25))) (= t 25.5)))
(check-sat)
(pop)
; broken twin: large starts above 26
(push)
(assert (and (and (> t 0) (not (or (< t 25) special)) (not (> t 26))) (= t 25.5)))
(check-sat)
(get-value (t special))
(pop)
