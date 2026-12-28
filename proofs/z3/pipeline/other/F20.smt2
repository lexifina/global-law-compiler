; proof-id: pf-24e4b2add833
; United States: 8 U.S.C. 1304(e) and Arizona Revised Statutes 13-1509(A), (F), carrying a registration document.
; Encoded: carry = the card is carried; permit = federal permission to stay continues. Federal offence: no card. State offence: no card and no permission.
; Assumed: an adult issued a card. Decided: Arizona v. United States, 567 U.S. 387 (2012), section 3 displaced, although both rules can be obeyed.
(set-logic ALL)
(declare-const carry Bool) (declare-const permit Bool)
(define-fun federal () Bool (not carry))
(define-fun state () Bool (and (not carry) (not permit)))

; one act can be charged twice
; expect: sat
(push 1)
(assert (and federal state))
(check-sat)
(pop 1)

; the state offence never reaches further than the federal one
; expect: unsat
(push 1)
(assert (not (=> state federal)))
(check-sat)
(pop 1)

; both rules can be obeyed
; expect: sat
(push 1)
(assert (and (not permit) (not federal) (not state)))
(check-sat)
(pop 1)

; two charges exactly when no card is carried and permission has ended
; expect: unsat
(push 1)
(assert (not (= (and federal state) (and (not carry) (not permit)))))
(check-sat)
(pop 1)

; control: with permission there is no second charge
; expect: unsat
(push 1)
(assert (and permit federal state))
(check-sat)
(pop 1)
