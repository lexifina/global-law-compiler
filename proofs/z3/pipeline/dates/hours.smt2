; proof-id: pf-58af7da08bdb
; Thirteen countries: how long the police may hold a person before a judge must act, in the constitution and in the procedure act.
; Encoded: x hours since the common starting event; the act and the constitution each a largest number of hours. Equal figures only show that the act
; allows no more hours: whether both count from the same event is an assumption, made for the ordinary case named on each line.
; The first question is the theorem. Each country line after it compares a figure with itself and is a trivial control, not a proof about the law: what is
; learned there is that the two texts state the same figure. South Africa adds the end of the first court day when the 48 hours end outside court hours;
; that part is left out.
(set-logic ALL)
(declare-const x Real) (declare-const con Real) (declare-const act Real)

; any two limits: a delay lawful under the act and too long under the constitution exists exactly when the act allows more
; expect: unsat
(push 1)
(assert (and (<= 0 con) (<= 0 act) (not (= (exists ((y Real)) (and (<= 0 y act) (> y con))) (> act con)))))
(check-sat)
(pop 1)

; Romania, constitution art. 23, Law 135/2010 art. 209: detention, suspect already present: both say 24 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 24) (> x 24)))
(check-sat)
(pop 1)

; control, Romania: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 25) (> x 24)))
(check-sat)
(pop 1)

; South Africa, constitution s. 35, Act 51 of 1977 s. 50: first appearance, ordinary court days: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, South Africa: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; India, constitution art. 22, BNSS 2023 s. 58: custody without warrant, journey left out: both say 24 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 24) (> x 24)))
(check-sat)
(pop 1)

; control, India: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 25) (> x 24)))
(check-sat)
(pop 1)

; Pakistan, constitution art. 10, Code of Criminal Procedure s. 61: arrest without warrant, journey left out: both say 24 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 24) (> x 24)))
(check-sat)
(pop 1)

; control, Pakistan: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 25) (> x 24)))
(check-sat)
(pop 1)

; Ukraine, constitution art. 29, Criminal Procedure Code arts. 209, 211: detention without a court order: both say 72 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 72) (> x 72)))
(check-sat)
(pop 1)

; control, Ukraine: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 73) (> x 72)))
(check-sat)
(pop 1)

; Colombia, constitution art. 28, Criminal Procedure Code art. 302: caught in the act, before a judge: both say 36 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 36) (> x 36)))
(check-sat)
(pop 1)

; control, Colombia: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 37) (> x 36)))
(check-sat)
(pop 1)

; Portugal, constitution art. 28, Criminal Procedure Code art. 254: first judicial review: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Portugal: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; Lithuania, constitution art. 20, Criminal Procedure Code art. 140: caught in the act, before a judge: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Lithuania: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; Italy, constitution art. 13, Criminal Procedure Code art. 390: request for validation: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Italy: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; Poland, constitution art. 41, Criminal Procedure Code art. 248: handed over to the court: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Poland: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; Estonia, constitution s. 20, Code of Criminal Procedure s. 217: custody without a court's permission: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Estonia: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; Czechia, Charter art. 8, Criminal Procedure Code s. 76: handed over to the court: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Czechia: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)

; Slovakia, constitution art. 17, Criminal Procedure Code s. 85: handed over to the court: both say 48 hours (trivial control)
; expect: unsat
(push 1)
(assert (and (<= 0 x 48) (> x 48)))
(check-sat)
(pop 1)

; control, Slovakia: one hour more in the act
; expect: sat
(push 1)
(assert (and (<= 0 x 49) (> x 48)))
(check-sat)
(pop 1)
