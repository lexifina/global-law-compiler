; proof-id: pf-81a504c8e034
(declare-const x Bool)
(declare-const a Bool)
(declare-const b Bool)
(declare-const c Bool)
(declare-const d Bool)
(assert (and (= a x) (= b a) (= c x) (= d c) (distinct b d)))
(check-sat)
