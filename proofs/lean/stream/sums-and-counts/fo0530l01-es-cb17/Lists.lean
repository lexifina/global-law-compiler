import Call
-- CB17.1 «treinta y cinco diputados elegidos en una circunscripción electoral».
def seats : Nat := 35
-- L44 «Los partidos ... inscritos» «más de una lista» «continuar o suceder».
-- Exactly two separate registered parties (not CB22 «agrupaciones electorales»).
structure Party where
  registered : Bool
  coalitionOrFederated : Bool
  successor : Bool
  repDay : Nat
  notified : Nat
  repAndDeputySigned : Bool
  listRepDay : Nat
  acceptsDay : Nat
  adminDay : Nat
  bankDay : Nat
  reportHours : Nat
  fileDay : Nat
  acceptanceAndDocs : Bool
  protectedOrConfusable : Bool
  publishedAndDisplayed : Nat
  proclamation : Nat
  publishedFinal : Nat
  regulars : Nat
  reserves : Nat
  firstWoman : Bool
-- L44bis «ordenados de forma alternativa» «sin separar titulares y suplentes».
-- Ordered list position determines sex, including the transition to substitutes.
def female (p : Party) (j : Nat) := if j%2 = 0 then p.firstWoman else !p.firstWoman
-- CB23 «como mínimo el cuarenta por ciento» «en cada tramo de cinco puestos»
-- «A las listas de suplentes se aplicarán las reglas»; use complete blocks only.
def balanced (p : Party) (start n : Nat) : Prop :=
  let count := ((List.range n).filter (fun i => female p (start+i))).length
  40*n ≤ 100*count ∧ 100*count ≤ 60*n
def parity (p : Party) : Prop :=
  p.regulars % 5 = 0 ∧ p.reserves % 5 = 0 ∧
  balanced p 0 p.regulars ∧ balanced p p.regulars p.reserves ∧
  balanced p 0 (p.regulars+p.reserves) ∧
  ((List.range ((p.regulars+p.reserves)/5)).all fun i =>
    let c := ((List.range 5).filter (fun j => female p (5*i+j))).length
    2 ≤ c && c ≤ 3) = true ∧
  ((List.range (p.regulars+p.reserves-1)).all fun j => female p j != female p (j+1)) = true
-- CB21 «un representante general y un suplente ... antes del noveno día» «dos días»
-- CB23 «entre el decimoquinto y el vigésimo día» «tantos candidatos como escaños»
-- «cinco suplentes como mínimo»; L45 «suscritas por los representantes» L46 «declaración
-- de aceptación ... documentos acreditativos», «no podrá ser superior a 10», «no induzcan a confusión».
-- CB24 «vigésimo segundo ... vigésimo séptimo ... vigésimo octavo día»; no defects to cure.
-- L47.4 «No procederá la proclamación de candidaturas que incumplan los requisitos».
-- CB20 «representantes generales o de candidaturas» L168 «antes del undécimo día»
-- «antes de la presentación»; designate the first candidate (also satisfies literal CB20.2),
-- notices next day, personal acceptance. General agents separate, copies to both boards.
-- CB42 «deberán nombrar un administrador electoral» L123 «Los candidatos no pueden ser
-- administradores electorales»; two separate adult citizens with full rights (94,95).
-- L174 «en el acto de presentación» written, accepted; L124 «veinticuatro horas siguientes»
-- account notice. One province, no spending, zero ledger, no aid sought.
def filed (p : Party) : Prop := p.registered = true ∧ p.coalitionOrFederated = false ∧
  p.successor = false ∧ 0 < p.repDay ∧ p.repDay < 9 ∧ p.repDay ≤ p.notified ∧
  p.notified ≤ p.repDay+2 ∧ p.repAndDeputySigned = true ∧
  p.repDay < p.listRepDay ∧ p.listRepDay < 11 ∧ p.listRepDay+1 ≤ p.acceptsDay ∧
  p.acceptsDay < p.fileDay ∧ p.adminDay = p.fileDay ∧ p.adminDay ≤ p.bankDay ∧
  p.reportHours ≤ 24 ∧ 15 ≤ p.fileDay ∧ p.fileDay ≤ 20 ∧
  p.acceptanceAndDocs = true ∧ p.protectedOrConfusable = false ∧
  p.publishedAndDisplayed = 22 ∧ p.proclamation = 27 ∧ p.publishedFinal = 28 ∧
  p.regulars = seats ∧ 5 ≤ p.reserves ∧ p.reserves ≤ 10 ∧ parity p
-- Distinct lawful party names, initials and symbols indexed by Bool, different signed
-- filings at the regional Junta. Ordered names indexed by voter serial, no other races.
-- L46.6 «Ningún candidato puede ... formar parte de más de una candidatura».
def serial (b : Bool) (j : Nat) := (if b then 45 else 0) + j
theorem separate (b d : Bool) (i j : Nat) (hi : i < 45) (hj : j < 45)
    (eq : serial b i = serial d j) : b = d ∧ i = j := by
  cases b <;> cases d <;> simp [serial] at * <;> omega
-- L169.3 «0,1 %» for certain national parties, not needed here. Even one percent
-- each can sign: serials 100..109,110..119 per thousand, no shared signer.
def paperwork (b : Bool) : Party :=
  ⟨true,false,false,7,8,true,9,11,(if b then 17 else 16),18,1,(if b then 17 else 16),true,false,22,27,28,35,5,b⟩
theorem accepted : ∀ b, filed (paperwork b) := by
  intro b; cases b <;> unfold filed parity balanced <;> decide
#print axioms separate
#print axioms accepted
/-- Controls: four substitutes are too few for a list, and with 46 places the two number ranges would meet. -/
theorem substitutes_control : ¬ filed { paperwork false with reserves := 4 } := by unfold filed; simp
theorem range_control : serial false 45 = serial true 0 := rfl
#print axioms substitutes_control
