; proof-id: pf-3e618caf0695
; Argentina, Ley 346 article 1(1), and France, Civil Code article 18: a child born in one country to a mother of the other.
; Text: "sea cual fuere la nacionalidad de sus padres"; "l'enfant dont l'un des parents au moins est français".
; Encoded: here = born in Argentina; mother = the mother is French. Assumed: no parent is a foreign minister or member of a legation (the exception in article
; 1(1)), the link to the mother is established, no later loss. Neither text has a clause that looks at the other grant, so each grant is one fact and the
; answers below follow from the encoding at once: what is learned is in the reading, not in the solver. Compare B1.smt2, where the second text does look.
(set-logic ALL)
(declare-const here Bool) (declare-const mother Bool)
(define-fun soil () Bool here)
(define-fun descent () Bool mother)
(define-fun barred () Bool (and mother (not here)))

; born there, mother holds the other nationality: 2 of the two grants
; expect: unsat
(push 1)
(assert (and (= here true) (= mother true) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 2)))
(check-sat)
(pop 1)

; born there, mother does not hold the other nationality: 1 of the two grants
; expect: unsat
(push 1)
(assert (and (= here true) (= mother false) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 1)))
(check-sat)
(pop 1)

; born elsewhere, mother holds the other nationality: 1 of the two grants
; expect: unsat
(push 1)
(assert (and (= here false) (= mother true) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 1)))
(check-sat)
(pop 1)

; born elsewhere, mother does not hold the other nationality: 0 of the two grants
; expect: unsat
(push 1)
(assert (and (= here false) (= mother false) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 0)))
(check-sat)
(pop 1)

; both grants can fall to one child
; expect: sat
(push 1)
(assert (and soil descent))
(check-sat)
(pop 1)

; exactly when it is born there to such a mother
; expect: unsat
(push 1)
(assert (not (= (and soil descent) (and here mother))))
(check-sat)
(pop 1)

; control: a bar on descent when the birthplace also grants leaves no such child
; expect: unsat
(push 1)
(assert (and soil barred))
(check-sat)
(pop 1)
