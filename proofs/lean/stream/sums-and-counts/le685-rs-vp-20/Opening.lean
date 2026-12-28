import Std
namespace Assembly
-- Ustav 100 «Народну скупштину чини 250 народних посланика».
-- MP ids by decreasing age, also in surname order in this witness.
def MPs := List.range 250
def majority (n : Nat) := decide (2*n > 250)
-- Rules 3 «најстарији народни посланик» chairs until Speaker; before groups
-- «по један, најмлађи, народни посланик са четири изборне листе».
-- Four election lists only. List identities cycle through the age order.
def party (m : Nat) := m % 4
def youngest (m : Nat) := m < 250 && (MPs.all fun j => party j != party m || j ≤ m)
def assistants := [246,247,248,249]
-- Rules 5–7 «на основу уверења ... и извештаја»; «комисију од три члана»;
-- «у сагласности са извештајем, чиме је потврђен мандат»; «полажу заклетву».
-- Both records represented by the actual MP and election list. At first sitting,
-- unanimous choice of [4,5,6] on eldest's motion, 4 chairs, all matches announced.
structure Start where
  notice : Nat
  day : Nat
  cert : Nat → Nat × Nat
  report : Nat → Nat × Nat
  oathDay : Nat
  attend : Nat → Bool
  ownCard : Nat → Nat
  votes : Nat → Nat → Bool
  speaker : Nat
  count : Nat
  coveredThrough : Nat
  close : Nat
-- Constitution 101 «најкасније 30 дана ... две трећине»; Rules 2,4, Act 16.
-- Start on previous speaker's call, first day after final results = day 1.
def verified (s : Start) (i : Nat) := s.cert i == (i,party i) && s.cert i == s.report i
def here (s : Start) (i : Nat) := verified s i && s.attend i && s.ownCard i == i
-- Rules 126–127 «15 секунди» «искључиво своје идентификационе картице»;
-- 105 «присутна већина»; require even absolute majorities at preparatory votes.
-- Stages 0 confirmation commission, 1 public mode for speaker, 2 roll call for
-- speaker (Rules 10 «гласа се прозивком»), 3 number, 4 secret mode for VPs.
def yes (s : Start) (stage : Nat) :=
  (MPs.filter fun m => here s m && s.votes stage m).length
-- Act 20 «из реда народних посланика ... најмање 30»; Rules 8,9,15,16
-- «име и презиме ... биографију и сагласност» «називе изборних листа»
-- «представника предлагача, образложење ... у писаном облику».
structure Paper where
  who : Nat
  signatures : List Nat
  rep : Nat
  nameBio : Nat × Nat
  listID : Nat
  reason : String
  consentBy : Nat
  delivered : Nat
  debate : Nat
-- Singleton written proposals, surname and biography records indexed by MP id,
-- delivered to chair/speaker; all copies distributed before debate, then listed.
def proper (s : Start) (p : Paper) :=
  p.who < 250 && here s p.who && p.signatures.length ≥ 30 &&
  p.signatures.all (fun m => m < 250 && here s m) && decide p.signatures.Nodup &&
  p.signatures.contains p.rep && p.nameBio == (p.who,p.who) &&
  p.listID == party p.who && p.reason != "" && p.consentBy == p.who &&
  p.delivered + 1 < p.debate
def writeFor (m start t : Nat) : Paper :=
  ⟨m,List.range' start 30,start,(m,m),party m,"Experience",m,t,t+60⟩
-- Constitution 104 «председника и једног или више потпредседника»;
-- Rules 13 «изабран је ... већина од укупног броја» (single speaker candidate).
-- Act 33 «престаје даном именовања ... новог сазива»; no earlier removal.
-- Ticks of 5s from 10:00. Regular sitting safeguards even for first sitting:
-- Rules 86 «најмање седам дана» written by prior speaker (time, place, agenda);
-- 87 «средом ... од 10,00 до 18,00 ... паузом од једног часа» Friday results,
-- Wednesday voting day, recess 2160..2880. 88 «најмање 84 ... већина».
-- 5-7 report at 500, oath (Act 17 «полажу заклетву») at 520;
-- 126 three ticks for each electronic vote starting 60, 720, 1610, 2000.
-- 131 «по азбучном реду ... записује изјаву» secretary calls each at
-- 750 + 3*i; chair echoes name and vote; recorded before the next call.
def schedule (s : Start) :=
  s.notice + 7 ≤ s.day && s.day % 7 == 5 &&
  (MPs.filter (here s)).length ≥ 84 && 720 + 3 < 750 &&
  750 + 3*MPs.length < 1600 && 2000 + 3 < 2160 &&
  3000 < s.close && s.close + 360 ≤ 5760
def opening (s : Start) :=
  schedule s && 0 < s.day && s.day ≤ 30 && s.day == s.oathDay && s.close + 360 ≤ s.coveredThrough &&
  MPs.all (here s) && 3*(MPs.filter (verified s)).length ≥ 2*250 &&
  majority (MPs.filter (here s)).length && assistants.all youngest &&
  assistants.map party == [2,3,0,1] &&
  proper s (writeFor s.speaker 150 600) && s.speaker != 0 &&
  (List.range 5).all fun i => majority (yes s i)
end Assembly
