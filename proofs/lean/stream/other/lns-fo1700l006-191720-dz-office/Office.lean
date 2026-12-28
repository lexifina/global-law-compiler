-- proof-id: pf-ce74f6706a84
import WllLemmas.FixedMass
open WllLemmas.CapacitySum
namespace Office
-- JORADP 29 (2 June 2013), p34. Same original establishment decision throughout.
-- Art1 « le nombre de postes supérieurs à caractère fonctionnel ... est fixé
-- conformément au tableau suivant »; 08-05 art38 « est fixé ... par arrêté conjoint ».
-- Rows « Chef cuisinier Chef magasinier Responsable de service intérieur
-- Chef d’atelier Chef de parc TOTAL »; only local column enters distribution.
structure Stock where
  cook : Nat
  store : Nat
  inside : Nat
  shop : Nat
  fleet : Nat
  deriving DecidableEq
-- « Les structures relevant de l’office national des œuvres universitaires »
-- « 751 445 445 388 59 2088 » (not siège « — 1 1 — 1 3 »).
def localStock : Stock := ⟨751,445,445,388,59⟩
def mass (s : Stock) := s.cook+s.store+s.inside+s.shop+s.fleet
-- « TOTAL ... 751 446 446 388 60 2091 »
def table (s : Stock) := s = localStock ∧ mass s = 2088 ∧
  (⟨s.cook,s.store+1,s.inside+1,s.shop,s.fleet+1⟩ : Stock) = ⟨751,446,446,388,60⟩ ∧
  mass s + 3 = 2091
-- The original distribution problem is activated by the order itself (Art3
-- « Le présent arrêté sera publié »); no hiring or later date condition.
theorem base : table localStock := ⟨rfl,rfl,rfl,rfl⟩
-- 03-312 art2 « structures locales dénommées “directions des œuvres universitaires”
-- et “résidences universitaires” »; inserted 17 « résidences qui lui sont rattachées ».
-- Each occurrence is an establishment unit; no assumptions on administrative lists.
structure MapOfUnits where
  dirs : List Nat
  homes : List Nat
def both (u : MapOfUnits) : List (Nat ⊕ Nat) :=
  u.dirs.map Sum.inl ++ u.homes.map Sum.inr
-- Art2 « cités au tableau ci-dessus, sont répartis comme suit ».
-- « un (1) poste supérieur » per bullet. Reach partitions POSTS not holders.
def eachOne {α : Type} (xs : List α) (n : Nat) := Reach (fun _ k => k = 1) xs n
-- In mixed rows even allow extra posts beyond the required slots.
def covers (u : MapOfUnits) (n : Nat) := ∃ k, eachOne (both u) k ∧ k ≤ n
-- « Au titre de chef d’atelier ... pour chaque résidence universitaire »;
-- « Au titre de chef de parc ... pour chaque direction des œuvres universitaires ».
-- BOTH « chef magasinier » and « responsable de service intérieur »:
-- « un (1) poste supérieur pour chaque direction des œuvres universitaires ;
-- — un (1) poste supérieur pour chaque résidence universitaire ».
-- Necessary projection: no restriction even on cooks (beds, catering units).
def allocation (u : MapOfUnits) (s : Stock) :=
  eachOne u.homes s.shop ∧ eachOne u.dirs s.fleet ∧ covers u s.store ∧ covers u s.inside

theorem demand (u : MapOfUnits) (s : Stock) (h : allocation u s) :
    s.shop + s.fleet ≤ s.store ∧ s.shop + s.fleet ≤ s.inside := by
  obtain ⟨a,b,⟨x,hx,c⟩,⟨y,hy,d⟩⟩ := h
  have e := (fixedMass 1 _ _).mp a
  have f := (fixedMass 1 _ _).mp b
  have g := (fixedMass 1 _ _).mp hx
  have i := (fixedMass 1 _ _).mp hy
  simp [both] at e f g i
  omega
-- Sensitivity: with one of each unit one mixed post fails, two work.
def sample : MapOfUnits := ⟨[0],[0]⟩
theorem sensitive : covers sample 2 ∧ ¬ covers sample 1 := by
  constructor
  · exact ⟨2,(fixedMass 1 _ _).mpr rfl,Nat.le_refl _⟩
  · rintro ⟨k,h,t⟩
    have e := (fixedMass 1 _ _).mp h
    change k = 2 at e
    omega

def plan (u : MapOfUnits) (s : Stock) := table s ∧ allocation u s
theorem published (u : MapOfUnits) (s : Stock) : ¬ plan u s := by
  intro h
  have eq : s = localStock := h.1.1
  have must := demand u s h.2
  subst s
  simp [localStock] at must
#print axioms base
#print axioms sensitive
#print axioms published
/-- Exact, any numbers of directorates and residences: the four posts can be spread as art 2 says iff the workshop
heads equal the residences, the fleet heads the directorates, and each mixed row has a post for every unit. -/
theorem allocation_iff (u : MapOfUnits) (s : Stock) : allocation u s ↔
    s.shop = u.homes.length ∧ s.fleet = u.dirs.length ∧
      u.dirs.length + u.homes.length ≤ s.store ∧ u.dirs.length + u.homes.length ≤ s.inside := by
  have c : ∀ n, covers u n ↔ u.dirs.length + u.homes.length ≤ n := by
    intro n
    unfold covers eachOne
    simp only [fixedMass, both, List.length_append, List.length_map, Nat.mul_one]
    exact ⟨fun ⟨k, h, t⟩ => h ▸ t, fun h => ⟨_, rfl, h⟩⟩
  unfold allocation eachOne
  rw [c, c, fixedMass, fixedMass, Nat.mul_one, Nat.mul_one]
/-- Control: with 447 posts in each mixed row (59 + 388) the published workshop and fleet figures can be spread. -/
theorem repaired : allocation ⟨List.range 59, List.range 388⟩ ⟨751,447,447,388,59⟩ := by
  rw [allocation_iff]; simp
end Office
#print axioms Office.allocation_iff
#print axioms Office.repaired
