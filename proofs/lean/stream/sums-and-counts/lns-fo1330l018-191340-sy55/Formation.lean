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
deriving DecidableEq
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
/-- Exact, every building whose flats are listed once each, whatever else holds of the meeting: some choice of
representatives allows a committee of three iff there are at least three flats. -/
theorem formation_any_iff (m : First) (h : m.flats.Nodup) :
    (∃ rep c years, formation (assembly m rep) c years) ↔ 3 ≤ m.flats.length := by
  constructor
  · rintro ⟨rep, c, years, f⟩
    exact Nat.le_of_not_lt fun small => incompatible m small rep c years f
  · intro big
    let rep : Flat → Person := fun f => if f = m.flats[0] then 0 else if f = m.flats[1] then 1 else 2
    have ne (i j : Nat) (hi : i < m.flats.length) (hj : j < m.flats.length) (hij : j < i) : m.flats[i] ≠ m.flats[j] :=
      (List.pairwise_iff_getElem.1 h j i hj hi hij).symm
    refine ⟨rep, [0,1,2], 2, rfl, by decide, rfl, fun p hp => ?_⟩
    have at0 : rep m.flats[0] = 0 := by simp [rep]
    have at1 : rep m.flats[1] = 1 := by simp [rep, ne 1 0 (by omega) (by omega) (by decide)]
    have at2 : rep m.flats[2] = 2 := by
      simp [rep, ne 2 0 (by omega) (by omega) (by decide), ne 2 1 (by omega) (by omega) (by decide)]
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    rcases hp with rfl | rfl | rfl
    · exact List.mem_map.2 ⟨_, List.getElem_mem _, at0⟩
    · exact List.mem_map.2 ⟨_, List.getElem_mem _, at1⟩
    · exact List.mem_map.2 ⟨_, List.getElem_mem _, at2⟩

/-- Exact, every first meeting that meets the base conditions: a committee of three can be chosen for some choice of
representatives iff the building has at least three flats. The planted fault is a building of three. -/
theorem formation_iff (m : First) (h : base m) :
    (∃ rep c years, formation (assembly m rep) c years) ↔ 3 ≤ m.flats.length := by
  exact formation_any_iff m ((List.pairwise_map.1 h.2.2.2.1).imp fun k e => k (congrArg _ e))
end SY55
#print axioms SY55.formation_iff
