import Std
namespace Election
-- An ordinary subdomain, Sept 1 indexed 1 through Oct 10 indexed 40.
-- §21 'we wrześniu', 'uczniów rekomendowanych przez dyrektora', 'od 3 do 5 osób
-- powołuje samorząd uczniowski'; §22 'spośród swoich członków przewodniczącego'.
-- Pupil identities within a district are roll indices. Commission = last m locals;
-- recommendations cover last rec locals. First of committee chosen to chair.
structure Poll where
  locals : Nat
  guests : Nat
  age : Nat
  resident : Bool
  secondary : Bool
  adultSchool : Bool
  ready : Bool
  recCount : Nat
  members : Nat
  appointedSept : Nat
  notice : Nat
  consent : Nat
  announce : Nat
  filed : Nat
  day : Nat
  sent : Nat
  nominees : List Nat
  papers : List (Option Nat)
  cards : Nat
  deriving Repr
-- §3 'spośród młodzieży zamieszkałej ... z wyłączeniem szkół dla dorosłych';
-- §19 'każda szkoła ponadpodstawowa, która zadeklarowała gotowość',
-- 'w szkołach, w których obwodzie mieszkają'; independent schools, no complexes.
-- Homogeneous pupils; attending locals followed by outside pupils of this precinct.
-- §24 'dopisuje go do listy wyborców', 'ważnej legitymacji szkolnej i listy wyborców'.
def size (p : Poll) := p.locals + p.guests
def electorate (p : Poll) := p.ready && p.resident && p.secondary && !p.adultSchool &&
  (p.cards == size p) -- number on augmented roll presenting valid cards
-- §10 'status ucznia do ukończenia 18. roku życia'; §21 'nie może być osoba kandydująca'.
def candidate (p : Poll) (i : Nat) := electorate p && p.age < 18 && i < size p &&
  (i < p.locals - p.members || p.locals ≤ i)
-- §20 'na 7 dni kalendarzowych', 'imię i nazwisko ... klasę i szkołę'.
-- nominees are indices of personally filed complete forms entered by the commission;
-- class I, names ordered by index. §23 'po uzyskaniu jego zgody ogłasza',
-- 'do dnia 10 października', 'jeden dzień', 'W terminie 3 dni roboczych'.
-- One simultaneous paper poll; sent = protocol completed and list with questionnaires sent.
def setup (p : Poll) : Bool := electorate p && 3 ≤ p.members && p.members ≤ 5 &&
  p.members ≤ p.recCount && p.recCount ≤ p.locals && 1 ≤ p.appointedSept &&
  p.appointedSept ≤ 30 && p.appointedSept < p.notice && p.notice < p.consent &&
  p.consent < p.announce && p.announce < p.filed && p.day == p.filed + 7 &&
  p.day ≤ 40 && p.sent == p.day + 1 && p.nominees.all (candidate p) &&
  ((p.nominees.zipWith (fun a b => decide (a < b)) (p.nominees.drop 1)).all id)
-- §§23–24 'alfabetycznie według nazwisk', 'znak „X” przy wybranym kandydacie',
-- 'tylko jeden głos'. One paper per pupil, none blank-marked (none counts for nobody).
def votes (p : Poll) (i : Nat) := p.papers.count (some i)
def regular (p : Poll) : Bool := setup p && p.papers.length == size p &&
  p.papers.all (fun b => b.any p.nominees.contains) && p.nominees.all (fun i => 0 < votes p i)
-- §19 'największą liczbę głosów', 'równej liczby głosów decyduje losowanie',
-- 'z powodu braku kandydatów'. Strict order, one surplus, no trigger for either remedy.
def orderByVote (p : Poll) := p.nominees.foldr (fun a xs => xs.takeWhile (fun b => votes p b > votes p a) ++ [a] ++ xs.dropWhile (fun b => votes p b > votes p a)) ([] : List Nat)
def ranked (p : Poll) : Bool := regular p && p.nominees.length > 2+p.guests &&
  ((((orderByVote p).map (votes p)).zipWith (fun a b => decide (a > b)) (((orderByVote p).map (votes p)).drop 1)).all id)
-- Sept 5,6,7,8,27 then Oct 4 and 5, 2022. Local or one guest per venue;
-- named by (venue,index). First two locals win plus guest where present.
def localPoll : Poll := ⟨10,0,15,true,true,false,true,3,3,5,6,7,8,27,34,35,[0,1,2],
  ([0,0,0,0,0,1,1,1,2,2].map some),10⟩
def host : Poll := { localPoll with guests := 1, cards := 11, nominees := [0,1,2,10], papers := [0,0,0,0,0,1,1,1,10,10,2].map some }
end Election
