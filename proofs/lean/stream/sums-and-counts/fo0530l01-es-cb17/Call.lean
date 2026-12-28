-- Each fact pattern is on the uncontested early-dissolution branch; days from publication.
-- CB DA3 «días naturales»; Statute 23 «previa deliberación del Gobierno», «por Decreto»
-- «durante el primer período ... cuando reste menos de un año ... moción de censura»
-- «antes de que transcurra un año ... convocado un proceso electoral estatal».
structure Call where
  deliberated : Bool
  firstSession : Bool
  yearsLeft : Nat
  yearsSince : Nat
  censure : Bool
  stateProcess : Bool
  nearEurope : Bool
  issueToBothGazettes : Nat
  media : Nat
  campaign : Nat
  days : Nat
  election : Nat
  assembly : Nat
  generalCount : Nat
  complaintDays : Nat
  proclaimDelay : Nat
  protests : Nat
  judicialSuspension : Bool
  badTables : Nat
  deathsOrDepartures : Nat
-- President's single dissolution & call decree, also setting the three dates/duration.
-- CB18 «Decreto del Presidente» «no superior a cuatro meses» «antes de cinco días»
-- Statute 10 «dentro de los veinticinco días siguientes»; L42.1 «al día siguiente»
-- «día quincuagésimo cuarto» L51 «día trigésimo octavo» «Dura quince días».
def Call.law (c : Call) : Prop :=
  c.deliberated = true ∧ c.firstSession = false ∧ 1 ≤ c.yearsLeft ∧ 1 ≤ c.yearsSince ∧
  c.censure = false ∧ c.stateProcess = false ∧ c.nearEurope = false ∧
  c.issueToBothGazettes = 1 ∧ c.media < 5 ∧ c.campaign = 38 ∧ c.days = 15 ∧
  c.campaign + c.days + 1 = c.election ∧ c.election = 54 ∧
  c.election < c.assembly ∧ c.assembly ≤ c.election + 25
-- L103 «quinto día siguiente», 107 «no más tarde del octavo día» (one public session)
-- L108.2 «un plazo de un día», .4 «sin que se produzcan reclamaciones o protestas»
-- «dentro del día siguiente», .4bis «suspensión cautelar»; CB16 «Proclamar a los diputados electos».
-- L113 «irregularidades invalidantes»; CB19 «fallecimiento, incapacidad o renuncia de un Diputado».
def Call.clean (c : Call) : Prop :=
  c.generalCount = c.election + 5 ∧ c.generalCount ≤ c.election + 8 ∧
  c.protests = 0 ∧ c.complaintDays = 1 ∧ c.proclaimDelay = 1 ∧
  c.generalCount + c.complaintDays + c.proclaimDelay < c.assembly ∧
  c.judicialSuspension = false ∧ c.badTables = 0 ∧ c.deathsOrDepartures = 0
-- years are completed years; term ends on original horizon (Statute 23.4).
def exampleCall : Call := ⟨true,false,2,4,false,false,false,1,2,38,15,54,74,59,1,1,0,false,0,0⟩
-- Shared voter traits and additional candidate traits on this restricted branch. Flags denote underlying facts,
-- not eligibility decisions; occupations/statuses exclude even the listed special offices.
structure Resident where
  spanish : Bool
  localRegister : Bool
  age : Nat
  census : Bool
  photoDNI : Bool
  convictions : Nat
  publicPosts : Nat
  royal : Bool
  militaryPoliceJudge : Bool
  electionOffice : Bool
  foreignService : Bool
  enterpriseOffices : Nat
  bachiller : Bool
-- Statute 4 «ciudadanos españoles ... vecindad administrativa»; CB2 «inscripción en el censo»
-- L2 «españoles mayores de edad», L3 «condenados por sentencia judicial firme»
-- L85 «documento nacional de identidad».
def Resident.voter (r : Resident) : Prop := r.spanish = true ∧ r.localRegister = true ∧
  18 ≤ r.age ∧ r.census = true ∧ r.photoDNI = true ∧ r.convictions = 0
-- CB3 «todos los electores que no se encuentren incursos ...» CB4 «hasta la celebración»
-- L6 «Son elegibles los españoles mayores de edad» CB6 «causas de inelegibilidad».
-- No office of any kind (including appointments, civil service or public-company posts),
-- no royal status, no conviction, unchanged from filing through election.
def Resident.stands (r : Resident) : Prop := r.voter ∧ r.publicPosts = 0 ∧ r.royal = false ∧
  r.militaryPoliceJudge = false ∧ r.electionOffice = false ∧ r.foreignService = false ∧
  r.enterpriseOffices = 0
def ordinary : Resident := ⟨true,true,40,true,true,0,0,false,false,false,false,0,true⟩
