; proof-id: pf-e65f07460656
(declare-const x Bool)
(declare-const a Bool)
(declare-const b Bool)
(declare-const c Bool)
(declare-const d Bool)
(assert (and (= a b) (= b a) (= c d) (= d c) (distinct b d)))
(check-sat)
