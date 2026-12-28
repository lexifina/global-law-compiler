; proof-id: pf-830458faa54f
; Mexico, constitution article 30 A) I, and Germany, Nationality Act section 4(1) and (4): a child born in one country to a mother of the other.
; Text: "Los que nazcan en territorio de la República, sea cual fuere la nacionalidad de sus padres"; "wenn ein Elternteil die deutsche Staatsangehörigkeit
; besitzt"; section 4(4): no German nationality by descent on a birth abroad when the German parent was born abroad after 31 December 1999 and lives there,
; "es sei denn, das Kind würde sonst staatenlos", or when the birth is reported within a year.
; Encoded: here = born in Mexico; abroad = born outside Germany; mother = the mother is German; cut = she was born abroad after 1999 and lives abroad;
; reported = the birth was reported within a year; soil = the Mexican grant; descent = the German one.
; Assumed: only the mother is German, no parent in state service, no other nationality for the child, no claim to restored nationality (section 4(5)), no later loss.
; Corrected 23 December 2026: an earlier version said that neither text looks at the other grant. Section 4(4) does, through the words on statelessness.
(set-logic ALL)
(declare-const here Bool) (declare-const abroad Bool) (declare-const mother Bool) (declare-const cut Bool) (declare-const reported Bool)
(define-fun soil () Bool here)
(define-fun bar () Bool (and abroad cut (not reported)))
(define-fun descent () Bool (and mother (or (not bar) (not soil))))
(define-fun blind () Bool (and mother (or (not bar) true)))
(assert (=> here abroad))

; born there, mother holds the other nationality, and she was born in Germany, or before 2000, or lives in Germany: 2 of the two grants
; expect: unsat
(push 1)
(assert (and (= here true) (= mother true) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 2)))
(check-sat)
(pop 1)

; born there, mother does not hold the other nationality, and she was born in Germany, or before 2000, or lives in Germany: 1 of the two grants
; expect: unsat
(push 1)
(assert (and (= here true) (= mother false) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 1)))
(check-sat)
(pop 1)

; born elsewhere, mother holds the other nationality, and she was born in Germany, or before 2000, or lives in Germany: 1 of the two grants
; expect: unsat
(push 1)
(assert (and (= here false) (= mother true) (not cut) (distinct (+ (ite soil 1 0) (ite descent 1 0)) 1)))
(check-sat)
(pop 1)

; born elsewhere, mother does not hold the other nationality, and she was born in Germany, or before 2000, or lives in Germany: 0 of the two grants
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

; exactly when it is born in Mexico to a German mother, and she is outside section 4(4) or the birth is reported within a year
; expect: unsat
(push 1)
(assert (not (= (and soil descent) (and here mother (or (not cut) reported)))))
(check-sat)
(pop 1)

; a child born in Mexico to a German mother has the Mexican nationality alone exactly when section 4(4) applies
; expect: unsat
(push 1)
(assert (and here mother (not (= (and soil (not descent)) (and cut (not reported))))))
(check-sat)
(pop 1)

; such a child exists
; expect: sat
(push 1)
(assert (and here mother soil (not descent)))
(check-sat)
(pop 1)

; born abroad where no nationality comes with the birth, the same child is German: the other grant decides
; expect: unsat
(push 1)
(assert (and abroad (not here) mother (not descent)))
(check-sat)
(pop 1)

; no child of a German mother is left with neither
; expect: unsat
(push 1)
(assert (and mother (not soil) (not descent)))
(check-sat)
(pop 1)

; control: if the test of statelessness overlooked the Mexican grant, section 4(4) would never apply
; expect: unsat
(push 1)
(assert (and mother (not blind)))
(check-sat)
(pop 1)

; control: without section 4(4) the simple rule "born there to such a mother" is right; with it, it is not
; expect: sat
(push 1)
(assert (not (= (and soil descent) (and here mother))))
(check-sat)
(pop 1)
