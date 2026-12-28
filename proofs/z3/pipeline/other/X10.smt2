; proof-id: pf-81a504c8e034
; Ireland: Tourist Traffic Act 1939 section 2 and National Tourism Development Authority Act 2003 section 12(1), (6), who is a "contractor".
; Text: section 2 gives the word "the meaning assigned to it by section 12(1)"; section 12(1) calls so a person with whom the Authority made an agreement.
; Encoded: x = there is a valid agreement; a, b (and a second reading c, d) = contractor under the 2003 and the 1939 act.
(set-logic ALL)
(declare-const x Bool) (declare-const a Bool) (declare-const b Bool) (declare-const c Bool) (declare-const d Bool)

; two readings of the pair never differ: the agreement decides
; expect: unsat
(push 1)
(assert (and (= a x) (= b a) (= c x) (= d c) (not (= b d))))
(check-sat)
(pop 1)

; both answers occur, one with and one without an agreement
; expect: sat
(push 1)
(assert (exists ((y Bool)) (and (= a x) (= b a) b (= c y) (= d c) (not d))))
(check-sat)
(pop 1)

; control: a 2003 definition that points back would leave both answers open
; expect: sat
(push 1)
(assert (and (= a b) (= b a) (= c d) (= d c) (distinct b d)))
(check-sat)
(pop 1)
