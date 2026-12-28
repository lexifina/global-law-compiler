; proof-id: pf-e8d79abc5972
; Spain: Ley 7/1985 article 141 and the parks ordinance of Alicante (2017) articles 49(1), 52(1)(a), annex I no. 15, minor infringements.
; Text: "Infracciones leves: hasta 750 euros" in the act; "multa de hasta 750 euros" in the ordinance.
; Encoded in cents: top the national ceiling, city the ordinance. Assumed: no special statute applies ("Salvo previsión legal distinta").
(set-logic ALL)
(declare-const x Int) (declare-const top Int) (declare-const city Int)

; no fine the city allows is above the national ceiling (trivial control: equal figures; the theorem is the third question)
; expect: unsat
(push 1)
(assert (and (= top 75000) (= city 75000) (<= 0 x city) (> x top)))
(check-sat)
(pop 1)

; the ceiling itself can be imposed
; expect: sat
(push 1)
(assert (and (= top 75000) (= city 75000) (= x 75000) (<= 0 x city) (<= x top)))
(check-sat)
(pop 1)

; any two ceilings: a fine above the national one exists exactly when the city ceiling is higher
; expect: unsat
(push 1)
(assert (and (<= 0 top) (<= 0 city) (not (= (exists ((y Int)) (and (<= 0 y city) (> y top))) (> city top)))))
(check-sat)
(pop 1)

; control: the city ceiling is one cent higher
; expect: sat
(push 1)
(assert (and (= top 75000) (= city 75001) (<= 0 x city) (> x top)))
(check-sat)
(pop 1)
