; proof-id: pf-c5de7f3bc5b6
; Directive 85/374/EEC article 3(3) and the Danish Law 371/1989 section 10, when a supplier answers for a defective product.
; Text: a supplier counts as producer where the producer "cannot be identified ... unless he informs the injured person, within a reasonable time"; the Danish
; rule made "an intermediary ... directly liable". Encoded: known = the producer can be identified; reply = the supplier named him or his own supplier in time.
; Assumed: no fault, no import, no own brand. Decided: case C-402/03; the Danish text is historical, quoted in the judgment.
; Directive (EU) 2024/2853 replaced the directive on 9 December 2026; products placed on the market before that day stay under it (article 21).
(set-logic ALL)
(declare-const known Bool) (declare-const reply Bool)
(define-fun directive () Bool (and (not known) (not reply)))
(define-fun danish () Bool true)

; a supplier answers under the Danish rule and not under the directive
; expect: sat
(push 1)
(assert (and danish (not directive)))
(check-sat)
(pop 1)

; exactly when the producer is known or was named in time
; expect: unsat
(push 1)
(assert (not (= (and danish (not directive)) (or known reply))))
(check-sat)
(pop 1)

; nobody answers under the directive alone
; expect: unsat
(push 1)
(assert (and directive (not danish)))
(check-sat)
(pop 1)

; control: a rule limited to unknown and unnamed producers shows no difference
; expect: unsat
(push 1)
(assert (and (not (or known reply)) (not directive)))
(check-sat)
(pop 1)
