import Lists
-- Identical sections in a hypothetical census, one table per section, no absent residents.
-- A voter is a pair (section, local roll position), in alphabetical order within section.
structure Table where
  size : Nat
  left : Nat
  right : Nat
  empty : Nat
  absent : Nat
  draw : Nat
  notify : Nat
  tableStart : Nat
  papers : Nat
  covers : Nat
  deliveryHour : Nat
  assemblyHour : Nat
  openHour : Nat
  closeHour : Nat
  interruptions : Nat
-- L25 «un Presidente y dos Vocales», 26 «menores de setenta años» «título de Bachiller»
-- «dos suplentes para cada uno» «vigésimo quinto y vigésimo noveno»; L27 «plazo de tres días»
-- «No pueden ser desempeñados por quienes se presenten como candidatos».
-- Public random draw outcome: nine consecutive distinct serials in each section,
-- first three act, rest attend as substitutes; all outside candidate and agent ranges.
def staff (r : Resident) (t : Table) : Prop := r.bachiller = true ∧ r.age < 65 ∧
  25 ≤ t.draw ∧ t.draw ≤ 29 ∧ t.draw ≤ t.notify ∧ t.notify ≤ t.draw+3 ∧
  120 ≤ t.tableStart ∧ t.tableStart+3*3 ≤ t.size ∧ t.tableStart+3 = t.left+t.right+t.empty ∧
  t.left+t.right ≤ t.tableStart
-- CB32-34 «modelo oficial» «según su orden de colocación» «no sobrepasará ... Censo Electoral»
-- «al menos una hora antes»; L81 «un número suficiente ... de cada candidatura».
-- Each paper is the official unchanged ordered nomination with party identifiers;
-- one urn & booth; two equal government paper stocks, even aggregated ≤ roll.
-- L80 «a las ocho horas», L84 «a las nueve horas ... hasta las veinte horas».
def stocks (t : Table) : Prop := 2*t.papers + t.covers ≤ t.size ∧
  t.left+t.right+t.empty ≤ t.covers ∧ t.left < t.papers ∧ t.right < t.papers ∧
  t.deliveryHour+1 ≤ t.openHour ∧ t.assemblyHour = 8 ∧ t.openHour = 9 ∧
  t.closeHour = 20 ∧ t.interruptions = 0
-- L4 «Nadie puede votar más de una vez» L86 «El voto es secreto» L88 «A continuación
-- votarán los miembros de la Mesa» (last three empties). Personal identified voters,
-- one slot each; no proxies, post, intervenors or spoiled papers. Outer none = absent,
-- some none = empty official envelope; some (some b) = one unaltered paper for b.
def boxes (t : Table) : List (Option (Option Bool)) :=
  List.replicate t.left (some (some false)) ++ List.replicate t.right (some (some true)) ++
  List.replicate t.empty (some none) ++ List.replicate t.absent none
-- L23 «máximo de dos mil ... mínimo de quinientos» «al menos con una Sección».
-- First section per municipality; remaining sections wholly inside one municipality each.
def fits (t : Table) (municipalities sections : Nat) : Prop :=
  0 < municipalities ∧ municipalities ≤ sections ∧ 500 ≤ t.size ∧ t.size ≤ 2000 ∧
  (boxes t).length = t.size ∧ 0 < t.left ∧ 0 < t.right ∧ stocks t
-- L96 «Se considera voto en blanco, pero válido, el sobre que no contenga papeleta».
theorem tally (t : Table) :
    (boxes t).count (some (some false)) = t.left ∧
    (boxes t).count (some (some true)) = t.right ∧
    (boxes t).count (some none) = t.empty ∧ (boxes t).count none = t.absent := by
  simp [boxes, List.count_append, List.count_replicate]
-- L106 «la suma de los votos admitidos ... Mesas»; L108.4 «los obtenidos por cada
-- candidatura más los votos en blanco». LOREG DA1 and CB DA1 «En todo lo no previsto».
def votes (t : Table) (n : Nat) (b : Bool) := n * (if b then t.right else t.left)
def total (t : Table) (n : Nat) := votes t n false + votes t n true + n*t.empty
def sample : Table := ⟨1000,12,1,487,500,26,27,497,240,520,8,8,9,20,0⟩
#print axioms tally
-- The counts in the share test agree with actual ballot contents, not supplied percentages.
theorem fromBoxes (t : Table) (n : Nat) :
    (∀ b, votes t n b = n * (boxes t).count (some (some b))) ∧
    total t n = n * ((boxes t).count (some (some false)) +
      (boxes t).count (some (some true)) + (boxes t).count (some none)) := by
  obtain ⟨hl,hr,he,_⟩ := tally t
  constructor
  · intro b; cases b <;> simp [votes,hl,hr]
  · simp [total,votes,hl,hr,he,Nat.mul_add]
#print axioms fromBoxes
/-- Control: one resident too many for the roll and the table is refused. -/
theorem roll_control : ¬ fits { sample with absent := 501 } 102 500 := by
  rintro ⟨_, _, _, _, h, _⟩
  simp only [boxes, sample, List.length_append, List.length_replicate] at h
  omega
#print axioms roll_control
