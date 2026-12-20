; proof-id: pf-9a6e83f26b02
(set-logic ALL)
(declare-const old Int)
(declare-const new Int)
; ordinary range still satisfiable
(push)
(assert (and (>= old 0) (= old 600) (= new 600) (>= new old)))
(check-sat)
(get-value (old new))
(pop)
; words only; compare title
(push)
(assert (and (>= old 0) (= old 400) (= new 600) (> new old)))
(check-sat)
(get-value (old new))
(pop)
; both readings at once
(push)
(assert (and (>= old 0) (= old 400) (= new 600) (= old 600)))
(check-sat)
(pop)
; figures only, strict increase
(push)
(assert (and (>= old 0) (= old 600) (= new 600) (> new old)))
(check-sat)
(pop)
; twin: change only new figure to 399: even words for old cannot save numeric target
(push)
(assert (and (>= old 0) (= old 400) (= new 399) (> new old)))
(check-sat)
(pop)
