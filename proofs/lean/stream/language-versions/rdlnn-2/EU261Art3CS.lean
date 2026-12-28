-- proof-id: pf-923987e19c77
import WllLemmas.VersionsExact
import WllLemmas.DeMorganSlip
/-!
RDLN-N (19 Dec 2026). Regulation (EC) No 261/2004, Article 3(1)(b): who is covered on a flight from a third country.
EN: "to passengers departing from an airport located in a third country to an airport situated in the territory of a
  Member State to which the Treaty applies, unless they received benefits or compensation and were given assistance in
  that third country, if the operating air carrier of the flight concerned is a Community carrier."
  (DE "es sei denn, sie haben in diesem Drittstaat Gegen- oder Ausgleichs- und Unterstützungsleistungen erhalten",
  DA "medmindre vedkommende har modtaget modydelser eller kompensation og har fået bistand": the same frame.)
CS (OJ special edition ch. 07 vol. 008 p. 10; no corrigendum on art. 3(1)(b), CS corrigenda 2009, 2020, 2022, 2024):
  "na cestující odlétající z letiště umístěného na území třetí země na letiště umístněné na území členského státu, na
  které se vztahuje Smlouva, pokud neobdrželi náhradu nebo odškodnění a nebyla jim poskytnuta pomoc v této třetí zemi
  a pokud je provozující letecký dopravce dopravcem Společenství."
  = covered IF they did not receive benefits or compensation AND were not given assistance.
Core Lean 4; shared lemmas WllLemmas.Versions, WllLemmas.DeMorganSlip.
-/
namespace RDLNN.EU261Art3

/-- One passenger on a flight departing from an airport in a third country. -/
structure Case where
  route : Bool  -- arrives at an airport in a Member State to which the Treaty applies, operated by a Community carrier
  ben   : Bool  -- received benefits in that third country
  comp  : Bool  -- received compensation in that third country
  asst  : Bool  -- was given assistance in that third country
deriving DecidableEq, Repr

/-- EN, natural parse: excluded when (benefits or compensation) and assistance. -/
def en1 (c : Case) : Bool := c.route && !((c.ben || c.comp) && c.asst)
/-- EN, the other parse a reader might take: excluded when benefits, or compensation and assistance. -/
def en2 (c : Case) : Bool := c.route && !(c.ben || (c.comp && c.asst))
def enLo (c : Case) : Bool := en1 c && en2 c
def enHi (c : Case) : Bool := en1 c || en2 c

/-- CS: "pokud neobdrželi náhradu nebo odškodnění" read as received neither (strict) or as missing at least one
    (loose); "a nebyla jim poskytnuta pomoc" = and were not given assistance (both readings). -/
def csLo (c : Case) : Bool := c.route && (!c.ben && !c.comp) && !c.asst
def csHi (c : Case) : Bool := c.route && (!c.ben || !c.comp) && !c.asst

theorem en_lo_le_hi : ∀ c, enLo c = true → enHi c = true := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide
theorem cs_lo_le_hi : ∀ c, csLo c = true → csHi c = true := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide

/-! ## The witness, as one plain question
A passenger flies from an airport in a third country to an airport in a Member State on a Community carrier.
In the third country the carrier gave them assistance (meals, a hotel) but no benefits and no compensation.
Does Regulation 261/2004 apply to them (art. 3(1)(b))? EN, DE, DA: yes. CS: no. -/
def w : Case := ⟨true, false, false, true⟩

theorem answers : enLo w = true ∧ csHi w = false := by decide

theorem no_common_reading :
    ¬ ∃ R, WllLemmas.Versions.Faithful enLo enHi R ∧ WllLemmas.Versions.Faithful csLo csHi R :=
  WllLemmas.Versions.no_common_two_of_witness enLo enHi csLo csHi w (by decide) (by decide)

/-- Every case, every pair of faithful readings: a passenger given assistance but neither benefits nor compensation
    is covered under every EN reading and under no CS reading. -/
theorem cs_drops_assisted : ∀ R S : Case → Bool,
    WllLemmas.Versions.Faithful enLo enHi R → WllLemmas.Versions.Faithful csLo csHi S →
    ∀ c : Case, c.route = true → c.asst = true → c.ben = false → c.comp = false → R c = true ∧ S c = false := by
  intro R S hR hS ⟨r, b, k, a⟩ hr ha hb hk
  simp only at hr ha hb hk
  subst hr ha hb hk
  refine ⟨(hR _).1 (by decide), ?_⟩
  cases hs : S ⟨true, false, false, true⟩
  · rfl
  · have := (hS _).2 hs
    exact absurd this (by decide)

/-- Exactly the cases every EN reading covers and every CS reading excludes. -/
theorem diverge_exactly : ∀ c : Case,
    (enLo c = true ∧ csHi c = false) ↔ (c.route = true ∧ c.asst = true ∧ c.ben = false ∧ c.comp = false) := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide

/-- CS never covers a passenger whom EN excludes under every reading. -/
theorem cs_never_wider : ∀ c, csHi c = true → enHi c = true := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide

/-- The CS frame is the shared De Morgan slip ("unless X and Y" rendered "if not X and not Y"), with
    X = benefits or compensation (strict CS reading), Y = assistance. -/
theorem cs_is_demorgan_slip : ∀ c : Case,
    csLo c = (c.route && WllLemmas.DeMorganSlip.slipped (c.ben || c.comp) c.asst) ∧
    en1 c = (c.route && WllLemmas.DeMorganSlip.unlessBoth (c.ben || c.comp) c.asst) := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide

/-- Exact, every passenger and every pair of faithful readings: the English and Czech texts always answer differently
exactly for a covered route with assistance and neither benefits nor compensation. -/
theorem forced_iff (c : Case) :
    (∀ R S, WllLemmas.Versions.Faithful enLo enHi R → WllLemmas.Versions.Faithful csLo csHi S → R c ≠ S c) ↔
      (c.route = true ∧ c.asst = true ∧ c.ben = false ∧ c.comp = false) := by
  rw [WllLemmas.Versions.forced_apart_iff _ _ _ _ en_lo_le_hi cs_lo_le_hi]
  obtain ⟨r, b, k, a⟩ := c
  revert r b k a; decide
/-- Control: with "nebo" for "a" before the assistance clause the Czech rule is the English one in its natural parse. -/
theorem or_control : ∀ c : Case, (c.route && ((!c.ben && !c.comp) || !c.asst)) = en1 c := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide
end RDLNN.EU261Art3

#print axioms RDLNN.EU261Art3.en_lo_le_hi
#print axioms RDLNN.EU261Art3.cs_lo_le_hi
#print axioms RDLNN.EU261Art3.answers
#print axioms RDLNN.EU261Art3.no_common_reading
#print axioms RDLNN.EU261Art3.cs_drops_assisted
#print axioms RDLNN.EU261Art3.diverge_exactly
#print axioms RDLNN.EU261Art3.cs_never_wider
#print axioms RDLNN.EU261Art3.cs_is_demorgan_slip
#print axioms WllLemmas.DeMorganSlip.slipped_le
#print axioms WllLemmas.DeMorganSlip.lost_exactly
#print axioms RDLNN.EU261Art3.forced_iff
#print axioms RDLNN.EU261Art3.or_control
