; proof-id: pf-2e57250b4072
; Brazil, constitution article 12 I a), and Canada, Citizenship Act section 3(1)(b) and (3)(a): a child born in one country to a mother of the other.
; Text: "os nascidos na República Federativa do Brasil, ainda que de pais estrangeiros"; "one of his parents ... was a citizen"; section 3(3)(a), for births since
; the amending act of 2025: not where the only Canadian parent is a citizen by descent born outside Canada and was not "physically present in Canada for at
; least 1,095 days before the person's birth".
; Encoded: here = born in Brazil, otherwise outside both countries or in Canada; abroad = born outside Canada; mother = the mother is Canadian; cut = she is a
; citizen by descent born outside Canada; days = her days in Canada before the birth.
; Assumed: only the mother is Canadian, no parent in service abroad, no other nationality, no later loss. Canada's own grant by birth on its soil is left out:
; for a birth in Canada the descent rule does not arise, and "descent" below then stands for that grant. Neither text looks at the other grant.
(set-logic ALL)
(declare-const here Bool) (declare-const abroad Bool) (declare-const mother Bool) (declare-const cut Bool) (declare-const days Int)
(define-fun soil () Bool here)
(define-fun descent () Bool (and mother (not (and abroad cut (< days 1095)))))
(define-fun barred () Bool (and descent (not here)))
(assert (and (=> here abroad) (>= days 0)))

; born there, mother holds the other nationality, and she was born in Canada: 2 of the two grants
; expect: unsat
(push 1)
(assert (and (= here true) (= mother true) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 2)))
(check-sat)
(pop 1)

; born there, mother does not hold the other nationality, and she was born in Canada: 1 of the two grants
; expect: unsat
(push 1)
(assert (and (= here true) (= mother false) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 1)))
(check-sat)
(pop 1)

; born elsewhere, mother holds the other nationality, and she was born in Canada: 1 of the two grants
; expect: unsat
(push 1)
(assert (and (= here false) (= mother true) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 1)))
(check-sat)
(pop 1)

; born elsewhere, mother does not hold the other nationality, and she was born in Canada: 0 of the two grants
; expect: unsat
(push 1)
(assert (and (= here false) (= mother false) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 0)))
(check-sat)
(pop 1)

; both grants can fall to one child
; expect: sat
(push 1)
(assert (and soil descent))
(check-sat)
(pop 1)

; exactly when it is born in Brazil to a Canadian mother who was born in Canada or spent 1,095 days there
; expect: unsat
(push 1)
(assert (not (= (and soil descent) (and here mother (or (not cut) (>= days 1095))))))
(check-sat)
(pop 1)

; a child of a Canadian mother can be born abroad, outside Brazil, with neither
; expect: sat
(push 1)
(assert (and mother abroad (not soil) (not descent)))
(check-sat)
(pop 1)

; control: a bar on descent when the birthplace also grants leaves no child with both
; expect: unsat
(push 1)
(assert (and soil barred))
(check-sat)
(pop 1)

; control: one day short of 1,095 is not enough
; expect: unsat
(push 1)
(assert (and here mother cut (= days 1094) descent))
(check-sat)
(pop 1)
