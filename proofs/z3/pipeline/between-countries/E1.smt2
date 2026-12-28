; proof-id: pf-9a7df43b4bcc
; Directive 85/374/EEC article 9(b) and the French Civil Code article 1386-2 (as of 1998), damage by defective products.
; Text: article 9(b) of the directive covers damage to property "with a lower threshold of 500 ECU"; the national text had no threshold.
; Encoded: loss in whole units, own = the national threshold. Assumed: private property, every other condition met. "Above" 500 is used; at 500 itself the
; directive's words could be read either way, which changes one case only. Decided: case C-52/00; the national text is historical, quoted in the judgment.
; Directive (EU) 2024/2853 replaced the directive on 9 December 2026; products placed on the market before that day stay under it (article 21).
(set-logic ALL)
(declare-const loss Int) (declare-const own Int)

; the national act covers a loss the directive leaves out
; expect: sat
(push 1)
(assert (and (> loss 0) (not (> loss 500))))
(check-sat)
(pop 1)

; exactly the losses from 1 to 500
; expect: unsat
(push 1)
(assert (not (= (and (> loss 0) (not (> loss 500))) (<= 1 loss 500))))
(check-sat)
(pop 1)

; nothing covered by the directive is lost
; expect: unsat
(push 1)
(assert (and (> loss 500) (not (> loss 0))))
(check-sat)
(pop 1)

; any national threshold: the coverage is the same exactly when it is 500
; expect: unsat
(push 1)
(assert (and (<= 0 own) (not (= (forall ((y Int)) (=> (> y 0) (= (> y own) (> y 500)))) (= own 500)))))
(check-sat)
(pop 1)

; control: with the threshold put in, no difference
; expect: unsat
(push 1)
(assert (and (= own 500) (distinct (> loss own) (> loss 500))))
(check-sat)
(pop 1)
