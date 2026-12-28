; proof-id: pf-7dfafd45905b
; Japan: Local Autonomy Act article 14(3), National Health Insurance Act article 127(1), and the Kyoto insurance ordinance article 22.
; Text: the general ceiling is 50,000 yen (五万円以下) "except where a law provides specially"; for a false or missing notice the special one is 100,000 (十万円以下).
; Encoded: top the special ceiling, city the ordinance's 100,000 yen. Assumed: the case is a notice under article 9(1) or (5).
(set-logic ALL)
(declare-const x Int) (declare-const top Int) (declare-const city Int)

; no fine the city allows is above the national ceiling (trivial control: equal figures; the theorem is the third question)
; expect: unsat
(push 1)
(assert (and (= top 100000) (= city 100000) (<= 0 x city) (> x top)))
(check-sat)
(pop 1)

; the ceiling itself can be imposed
; expect: sat
(push 1)
(assert (and (= top 100000) (= city 100000) (= x 100000) (<= 0 x city) (<= x top)))
(check-sat)
(pop 1)

; any two ceilings: a fine above the national one exists exactly when the city ceiling is higher
; expect: unsat
(push 1)
(assert (and (<= 0 top) (<= 0 city) (not (= (exists ((y Int)) (and (<= 0 y city) (> y top))) (> city top)))))
(check-sat)
(pop 1)

; control: only the general ceiling of 50,000 yen applies
; expect: sat
(push 1)
(assert (and (= top 50000) (= city 100000) (<= 0 x city) (> x top)))
(check-sat)
(pop 1)
