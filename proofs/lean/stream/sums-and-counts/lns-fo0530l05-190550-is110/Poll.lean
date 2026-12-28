import Std
namespace IS
-- 7 “Landinu er skipt í kjördæmi” in the order of 9. 9 “Þingsæti eru 63”
-- “sex] kjördæmissæti og eitt jöfnunarsæti”, “níu ... og eitt”,
-- “tólf] kjördæmissæti og tvö”, “níu kjördæmissæti og tvö”.
abbrev D := Fin 6
def fixed (d : D) := [6,9,9,12,9,9][d.val]!
def adj (d : D) := if d.val < 3 then 1 else 2
def seats (d : D) := fixed d + adj d
-- 3 “íslenskur ríkisborgari sem náð hefur 18 ára aldri ... á lögheimili hér á landi”
-- 6 “hefur óflekkað mannorð. Hæstaréttardómarar eru þó ekki kjörgengir”
-- Hypothetical rolls with common lower bounds, never convicted, stable domicile.
structure Poll where
  minAge : Nat
  icelandic : Bool
  residentDays : Nat
  convictions : Nat
  supremeJudge : Bool
  year : Nat
  termYears : Nat
  noticeDays : Nat
  filingDays : Nat
  rollPerSeat : Nat
  namesPerSeat : Nat
  sponsorsPerSeat : Nat
  votes : D → Bool → Nat
  blanks : D → Nat
  letters : List Nat
-- 39e “allir listar ... fyrir sömu stjórnmálasamtök eiga saman”;
-- 45d “merktir sama bókstaf í öllum kjördæmum”. Four distinct already registered
-- organisations, first two stand only NW, second two everywhere else. Local
-- list order Bool, organisation identified by (NW?, second?).
abbrev Party := Bool × Bool
def org (d : D) (b : Bool) : Party := (decide (d.val = 0), b)
def districts := List.finRange 6
def roll (x : Poll) (d : D) := x.rollPerSeat * seats d
-- 85 “X í ferning ... þess lista”; 102 “ógilt ef: a. kjörseðill er auður”
-- one official paper per attending voter; two successive blocks of single
-- unmodified X votes then a block of blank papers, rest do not attend.
def valid (x : Poll) (d : D) := x.votes d false + x.votes d true
def cast (x : Poll) (d : D) := valid x d + x.blanks d
-- 37 “a.m.k. jafnmörg nöfn ... aldrei fleiri en tvöföld sú tala”
-- 39 “hverjir tveir menn séu umboðsmenn”, “30 að lágmarki og 40 að hámarki”
-- “sami kjósandi ekki mæla með fleiri en einum lista ... Frambjóðendur ... ekki”
-- IDs = (district,index). For each list reserve consecutive disjoint blocks
-- [names | sponsors | two agents], then reserve 1000 other people for staff.
-- 112 “tvöfalt fleiri ... þó aldrei færri en þrír”: test even a sweep.
-- 39a “yfirlýsing allra” (all consent); 37 “nafn frambjóðanda, lögheimili,
-- kennitölu og stöðu eða starfsheiti hans”: official particulars for each ID.
def capacity (x : Poll) (d : D) : Bool :=
  let n := seats d * x.namesPerSeat
  let s := seats d * x.sponsorsPerSeat
  decide (seats d ≤ n ∧ n ≤ 2 * seats d ∧ max 3 (2 * seats d) ≤ n ∧
    30 * seats d ≤ s ∧ s ≤ 40 * seats d ∧ 2 * (n+s+2) + 1000 ≤ roll x d ∧
    0 < x.votes d false ∧ 0 < x.votes d true ∧ cast x d ≤ roll x d)
-- 23 “Kjörtímabilið er fjögur ár”; 143 “1. janúar 2022” (not outgoing term).
-- 8 “56 dögum fyrir kjördag”; 27 “12 á hádegi [38] dögum”; 28 “á viðmiðunardegi”
-- 36 “12 á hádegi 36 dögum fyrir kjördag”. Ordinary end of term, no dissolution.
-- 39b “samkvæmt skrá ráðuneytisins”: letters represented by distinct registry IDs.
-- Sufficient timing margins: file strictly before deadline day and announce
-- in time for boundary day. 23 “sama vikudag í mánuði”: use same first Saturday.
def ready (x : Poll) : Bool :=
  decide (x.year > 2022 ∧ x.termYears = 4 ∧ x.noticeDays ≥ 56 ∧
    x.noticeDays > x.filingDays ∧ x.filingDays > 36 ∧ x.residentDays ≥ x.noticeDays ∧
    x.residentDays ≥ 38 ∧ x.icelandic = true ∧ x.minAge ≥ 18 ∧ x.convictions = 0 ∧
    x.supremeJudge = false ∧ x.letters.length = 4 ∧ x.letters.Nodup ∧
    x.rollPerSeat > 0) && districts.all (capacity x) &&
  -- 8 “nokkurn veginn jafnmargir”; 10 “helmingi færri” excluded also at previous poll
  districts.all (fun d => districts.all fun e => decide (roll x d * seats e < 2 * roll x e * seats d))
end IS
