-- proof-id: pf-dee636d080ec
import WllLemmas.MandatoryRoster
namespace SY55
abbrev Person := Nat
-- Art 1 «وحده مستقلة ... وفق ما هو مسجل في القيود العقارية»
-- «الشاغل – هو من يشغل الشقة سواء كان مالكاً ...»
-- Restricted facts: one building, complete list of units, one resident owner per unit.
structure Flat where
  registry : Nat
  independent : Bool
  owner : Person
  age : Nat
  request : Bool
  attending : Bool
  yes : Bool
structure First where
  flats : List Flat
  year : Nat
  month : Nat
  municipalHead : Person
  caller : Person
  attendingDelegate : Person
  sentBy : Person
-- Art 9 «ثماني شقق فأكثر ... تقل شققه عن هذا العدد بناءً على طلب أكثرية شاغلي البناء»
def covered (fs : List Flat) : Prop :=
  8 ≤ fs.length ∨ (fs.length < 8 ∧ fs.length < 2 * (fs.filter Flat.request).length)
-- Art 13 «من أول الشهر الذي يلي تاريخ صدوره» 29-10-2002م; only this edition.
-- Art 2 «بدعوة من رئيس ... البلدية ... وبحضور مندوب عنه»
-- «بحضور أكثرية الشاغلين المطلقة» first call, owners personally present for quorum.
def base (m : First) : Prop :=
  1 ≤ m.month ∧ m.month ≤ 12 ∧ 2002*12+11 ≤ m.year*12+m.month ∧
  (m.flats.map Flat.registry).Nodup ∧ (m.flats.map Flat.owner).Nodup ∧
  m.flats.all (fun f => f.independent && decide (f.age ≥ 30)) = true ∧
  covered m.flats ∧ m.caller = m.municipalHead ∧ m.sentBy = m.caller ∧
  m.attendingDelegate ∉ m.flats.map Flat.owner ∧
  m.flats.length < 2 * (m.flats.filter Flat.attending).length
-- Art 2 «بالأكثرية المطلقة من الحاضرين» possible support, not assumed election;
-- even count the nonvoting delegate in the denominator in this personal attendance example.
def support (m : First) : Prop :=
  (m.flats.filter Flat.attending).length + 1 <
    2 * (m.flats.filter fun f => f.attending && f.yes).length
-- Art 1 «شاغلو الشقق ... أو من يمثلهم» art 3 «لشاغلي كل شقة من البناء ممثل واحد في الهيئة»
-- Any designation, even shared. No extra qualification imposed on representatives.
def assembly (m : First) (rep : Flat → Person) := m.flats.map rep
-- Arts 2,3 «تنتخب الهيئة اللجنة» «الهيئة التي تنتخب لجنة إدارية»
-- Art 5(a) «تتألف اللجنة من ثلاثة أعضاء وتنتخبهم الهيئة من بين أعضائها لمدة سنتين»
-- Persons, not offices. Necessary conditions only: relax all voting restrictions and
-- Art 10 «شروط عضوية اللجنة وإجراءات انتخابها» to allow every proposed list.
def formation (a c : List Person) (years : Nat) : Prop :=
  c.length = 3 ∧ c.Nodup ∧ years = 2 ∧ ∀ p ∈ c, p ∈ a

def meeting : First :=
  ⟨[⟨101,true,1,40,true,true,true⟩, ⟨102,true,2,38,true,true,true⟩],2003,1,7,7,8,7⟩
theorem reachable : base meeting ∧ support meeting ∧ meeting.flats.length = 2 ∧
    assembly meeting Flat.owner = [1,2] := by
  unfold base support covered assembly meeting
  decide
-- Even the relaxed election is impossible, for every representative and ballot result.
theorem incompatible (m : First) (small : m.flats.length < 3)
    (rep : Flat → Person) (c : List Person) (years : Nat) :
    ¬ formation (assembly m rep) c years := by
  rintro ⟨size, unique, _, inside⟩
  exact WllLemmas.MandatoryRoster.excess c m.flats.length unique (by omega)
    (assembly m rep) (by simp [assembly]) inside

theorem witness : base meeting ∧ support meeting ∧ ∀ rep c years,
    ¬ formation (assembly meeting rep) c years := by
  exact ⟨reachable.1,reachable.2.1,incompatible meeting (by decide)⟩
#print axioms reachable
#print axioms incompatible
#print axioms witness
end SY55
