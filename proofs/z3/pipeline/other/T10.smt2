; proof-id: pf-870cad6a06e1
; Colombia: Constitution article 28 with C-239/12, and Ley 906 of 2004 article 298 paragraph 2, a person arrested at sea.
; Text: the Constitution gives 36 hours to bring the person before a judge; the court counts them from arrival in port ("36 horas siguientes a la llegada a
; puerto colombiano"); the printed code counts "a partir del momento en el cual se verifique que las sustancias transportadas
; son ilícitas en el puerto". Encoded in hours from arrival: v that finding, x the handover. Assumed: the arrest is valid and no other excuse applies.
; Decided: C-239/12 upholds the paragraph only on the understanding that the 36 hours run from arrival (decision read on the court's page on 23 December 2026).
; So the gap below is in the printed words, not in the law in force. Paragraph 3 of the same article, on fishing, added by Ley 1851 of 2017, counts from arrival in so many words.
(set-logic ALL)
(declare-const v Int) (declare-const x Int) (declare-const n Int)

; a handover in time under the code is late under the ruling
; expect: sat
(push 1)
(assert (and (<= 0 v 2) (<= v x) (> x 36) (<= x (+ 36 v))))
(check-sat)
(pop 1)

; for any limit n and any confirmation delay v: this happens exactly when v is above 0
; expect: unsat
(push 1)
(assert (and (<= 0 v) (<= 0 n) (not (= (exists ((x Real)) (and (<= v x) (> x n) (<= x (+ n v)))) (> v 0)))))
(check-sat)
(pop 1)

; control: counted from arrival, no handover is late
; expect: unsat
(push 1)
(assert (and (<= 0 v) (<= v x) (> x 36) (<= x 36)))
(check-sat)
(pop 1)
