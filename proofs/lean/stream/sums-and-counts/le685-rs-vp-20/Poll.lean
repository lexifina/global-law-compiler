import Opening
namespace Assembly
-- Act 24 «утврђује број ... посебном одлуком» Rules 14 «на предлог председника».
-- Rules 17 «Пре ... на предлог председника ... тајно или јавно».
-- First sitting ticks: after oaths, proposal 600, speaker elected at 1500;
-- speaker proposes count at 1600 (vote 1610), secret at 1990 (vote 2000).
structure Poll where
  s : Start
  countMover : Nat
  modeMover : Nat
  papers : List Paper
  printed : List Nat
  marks : Nat → List Nat
  unclear : Nat → Bool
  dropTime : Nat → Nat
-- Rules 15 «једног или више ... највише до ... броја» one per group,
-- distinct disjoint signers, art 16 «по азбучном реду презимена»;
-- 18 «руководи председник ... Кандидат ... не може да помаже».
def nominations (p : Poll) :=
  p.countMover == p.s.speaker && p.modeMover == p.s.speaker && 1 ≤ p.s.count &&
  p.papers.all (fun f => proper p.s f && 1613 < f.delivered && f.debate < 1950 &&
    f.who != p.s.speaker && !assistants.contains f.who) &&
  decide (p.papers.flatMap Paper.signatures).Nodup &&
  decide (p.papers.map Paper.who).Nodup &&
  p.printed.length == p.papers.length && p.papers.all (fun f => p.printed.contains f.who) &&
  decide (p.printed.Pairwise (· < ·)) && decide p.printed.Nodup
-- Rules 132 «Штампа се 250 ... исте величине, облика и боје ... печатом».
-- 133 «Председник комисије је најстарији» 246 leads four youngest before groups;
-- identical sealed papers with number/name rows, signed minutes to speaker.
-- 134 «заокруживањем редног броја»; 19 «највише за онолико ... колико се бира».
def serials (p : Poll) := List.range' 1 p.printed.length
def sheet (p : Poll) := (serials p).zip p.printed
def stock (p : Poll) := List.replicate 250 (sheet p)
-- 135–137 speaker & continuing secretary, art 3 first-session assistants.
-- «пошто је претходно прозван» «означава ... да је ... гласао»:
-- at 2990 assign duration before first call. Each id called in order, one
-- issue recorded then one deposit recorded in initially empty transparent box.
def callAt (m : Nat) := 3000 + m*6
def issued (p : Poll) (m : Nat) := here p.s m && m < (stock p).length
def box (p : Poll) := MPs.filter fun m => issued p m &&
  callAt m + 1 < p.dropTime m && p.dropTime m < callAt m + 6 && p.dropTime m < p.s.close
-- 139 «непопуњени ... не може са сигурношћу утврдити» and
-- «већи број кандидата од броја који се бира» invalid, never change denominator.
def valid (p : Poll) (m : Nat) :=
  let xs := p.marks m
  !xs.isEmpty && !p.unclear m && decide xs.Nodup && xs.length ≤ p.s.count &&
  xs.all (serials p).contains
-- 137–138 unused sealed before opening in same room; count valid, invalid,
-- «гласова које су добили поједини кандидати» not individual yes/no polls.
def accepted (p : Poll) := (box p).filter (valid p)
def totals (p : Poll) (c : Nat) := ((accepted p).filter fun m =>
  (sheet p).any fun row => row.2 == c && (p.marks m).contains row.1).length
def base (p : Poll) := opening p.s && nominations p &&
  (box p).length == 250 && (accepted p).length == 250
-- Act 24 fixed number; even permit unfilled places and arbitrary assignment.
def fits (p : Poll) (r : List Nat) : Prop := r.length ≤ p.s.count
-- Art 20 «изабран је кандидат за кога је гласала већина од укупног броја».
def mandatory (p : Poll) := p.printed.filter fun c => majority (totals p c)
def declaration (p : Poll) (r : List Nat) : Prop := ∀ c ∈ mandatory p, c ∈ r
-- «за онај број ... који није изабран ... између преосталих кандидата»;
-- after second «понавља се поступак ... који није изабран». Neither unseats.
def next (p : Poll) (r : List Nat) :=
  (p.s.count - r.length, p.printed.filter fun c => !r.contains c)
-- Rules 33 «оставком, разрешењем или престанком мандата» only later.
-- 140 «објављује резултат» first decision required even if later action occurs.
def outcome (p : Poll) (rounds : List (List Nat)) : Prop :=
  ∃ r tail, rounds = r :: tail ∧ fits p r ∧ declaration p r
end Assembly
