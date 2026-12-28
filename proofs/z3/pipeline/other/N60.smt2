; proof-id: pf-c66606bfe5af
; Spain: Constitution articles 17(2) and 55(2) and Ley Orgánica 9/1984 article 13 (historical), custody beyond 72 hours before a judge has approved it.
; Encoded in hours from arrest: r the request, made before hour 72; a the ruling, within 24 hours of the request; x a moment in custody, at most seven days
; beyond 72. Decided: STC 199/1987, reason 8. The act is historical and not in the held collection;
; article 13 was read again on 23 December 2026 on the official page (boe.es, BOE-A-1985-63): 72 hours, up to seven more days, a ruling within 24 hours.
(set-logic ALL)
(declare-const r Real) (declare-const a Real) (declare-const x Real) (declare-const q Real) (declare-const d Real)

; custody can run past hour 72 with no ruling yet
; expect: sat
(push 1)
(assert (and (<= 0 r) (< r 72) (<= r a (+ r 24)) (<= x (+ 72 (* 7 24))) (< 72 x a)))
(check-sat)
(pop 1)

; no such moment lies at or after hour 96
; expect: unsat
(push 1)
(assert (and (<= 0 r) (< r 72) (<= r a (+ r 24)) (< x a) (>= x 96)))
(check-sat)
(pop 1)

; every moment from 72 to 96 is one: ask halfway between it less 24 and hour 72, rule 24 hours later
; expect: unsat
(push 1)
(assert (and (< 72 x) (< x 96) (not (let ((r (/ (+ (- x 24) 72) 2))) (and (<= 0 r) (< r 72) (< x (+ r 24)))))))
(check-sat)
(pop 1)

; any request deadline q and ruling time d with q + d at most 72: no gap
; expect: unsat
(push 1)
(assert (and (<= 0 r q) (<= r a (+ r d)) (< 72 x a) (<= (+ q d) 72)))
(check-sat)
(pop 1)

; with q + d above 72: a gap, by asking at q and ruling at q + d
; expect: unsat
(push 1)
(assert (and (<= 0 q) (<= 0 d) (> (+ q d) 72) (not (let ((x (/ (+ 72 q d) 2))) (< 72 x (+ q d))))))
(check-sat)
(pop 1)

; control: a request by hour 48 closes it
; expect: unsat
(push 1)
(assert (and (<= 0 r 48) (<= r a (+ r 24)) (< 72 x a)))
(check-sat)
(pop 1)
