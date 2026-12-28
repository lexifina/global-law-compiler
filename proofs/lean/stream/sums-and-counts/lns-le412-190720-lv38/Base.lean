import Init
namespace LV
-- §§7,8 “piecos vēlēšanu apgabalos”; “visu vēlētāju skaitu dala ar skaitli 100”
-- Satversme 5 “simts tautas priekšstāvjiem”, 7 “proporcionāli katra apgabala vēlētāju skaitam”.
-- Subdomain: equal registers after adding abroad to Riga, exact quotas (no remainders).
abbrev District := Fin 5
abbrev Party := Fin 21  -- distinct registered names; same universe in every district
structure Facts where
  electors : Nat  -- per district, at five months
  publication : Nat
  month : Nat
  day : Nat
  weekday : Nat -- ISO
  hour : Nat
  dissolution : Bool
  recalled : Bool
  foundedYears : Nat
  rollMonths : Nat
  fileBefore : Nat
  wages : Nat
  members : Nat -- per district per party
  nominees : Nat -- per list
  programme : Nat
  age : Nat
  -- Homogeneous full-rights citizens; primitive facts, not conclusions of eligibility.
  citizen : Bool
  fullRights : Bool
  registered : Bool
  authorised : Bool
  signature : Bool
  application : Bool
  paymentRecord : Bool
  consent : Bool
  manifesto : Bool
  declaration : Bool
  language : Bool
  particulars : Bool
  ward : Bool
  jailed : Bool
  intentional : Bool
  uncleared : Bool
  atrocious : Bool
  medical : Bool
  foreignAgent : Bool
  sovietStaff : Bool
  active91 : Bool
  ban : Bool
  conflictingJob : Bool
  dead : Bool
  idShown : Bool
  checkedFresh : Bool
  signed : Bool
  closedEnv : Bool
  stamp : Bool
  properLabel : Bool
  torn : Bool
  manual : Bool
  offence : Bool
  materialBreach : Bool
  votes : Party → Nat -- size of supporter block in EACH district, not a result
  blanks : Nat
-- §§1,4 “sasnieguši 18 gadu vecumu”, “vecāks par 21 gadu”; Satversme 8–9 “pilntiesīgu Latvijas pilsoni”.
def franchise (f : Facts) := f.citizen && f.fullRights && decide (18 ≤ f.age)
-- Clean subdomain of §§5–6,13: “aizgādnību”, “brīvības atņemšanas vietās”,
-- “tīšu noziedzīgu nodarījumu”, “sodāmība dzēsta vai noņemta”, “sevišķi smagiem noziegumiem”,
-- “medicīniska rakstura piespiedu līdzeklis, kas nav atcelts”, “ārvalstu valsts drošības dienestu”,
-- “štata darbinieki”, “pēc 1991.gada 13.janvāra”, “aizliegumu kandidēt”, “kandidāts miris”.
-- No past staff or political activity, offices, crime, disability or order incl. excepted cases.
def nominee (f : Facts) := franchise f && decide (21 < f.age) &&
  !(f.ward || f.jailed || ((f.intentional || f.ban) && f.uncleared) || f.atrocious ||
    f.medical || f.foreignAgent || f.sovietStaff || f.active91 || f.conflictingJob || f.dead)
-- §8 “piecus mēnešus pirms”, “ne vēlāk kā simt četrdesmit piecas dienas”
def unit (f : Facts) := (5*f.electors)/100
def quota (f : Facts) := f.electors / unit f
-- §§9–13 “reģistrēta politiskā partija”, “vienu gadu”, “500 biedru”, “iepriekšējo 12 mēnešu laikā”,
-- “simt piekto dienu”, “deviņdesmitā diena”, “par pieciem kandidātiem pārsniegt”,
-- “valdes pilnvarota persona”, “paraksta”, “lietojumprogrammu”, “piekrīt”, “10 000 iespiedzīmes”,
-- “parakstīta deklarācija”, “prot valsts valodu”, “parakstītas ziņas” (complete signed particulars incl. disclosures),
-- “maksājuma uzdevumā”, “visos vēlēšanu apgabalos”, “tiek reģistrēti”. TP13–14 “2027. gada 1. janvārī”,
-- “līdz 2026. gada 4. oktobrim ... sešu minimālo mēnešalgu apmērā” (not §12 default 11).
def filing26 (f : Facts) := nominee f && f.registered && f.authorised && f.signature &&
  f.application && f.paymentRecord && f.consent && f.manifesto && f.declaration && f.language &&
  f.particulars && decide (1 ≤ f.foundedYears ∧ 500 ≤ 5*f.members ∧ f.rollMonths < 12 ∧
    90 ≤ f.fileBefore ∧ f.fileBefore ≤ 105 ∧ f.programme ≤ 10000 ∧ f.wages = 6 ∧
    quota f ≤ f.nominees ∧ f.nominees ≤ quota f + 5 ∧ f.nominees ≤ f.members)
-- §§10(3),22 “vienā vēlēšanu apgabalā”, “Katrs drīkst balsot tikai vienu reizi”.
-- Person identified by district, party, block index; initial members include nominees.
abbrev Person := District × Party × Nat
def person (d : District) (p : Party) (i : Nat) : Person := (d,p,i)
theorem unique (d e : District) (p q : Party) (i j : Nat)
    (h : person d p i = person e q j) : d=e ∧ p=q ∧ i=j := by simpa [person] using h
end LV
