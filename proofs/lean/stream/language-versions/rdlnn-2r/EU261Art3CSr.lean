-- proof-id: pf-ec904fc7ecd8
import WllLemmas.VersionsExact
import WllLemmas.DeMorganSlip
/-!
RDLN-O (19 Dec 2026), repair of rdlnn-2 (RDLN-N), narrowed as the proof check asked: EN and CS ONLY, stated through
the bounds (narrowest / widest faithful reading of each version) and, where it says "every pair" or "some pair",
proved over all faithful readings. No claim about any other language version.

Regulation (EC) No 261/2004, Article 3(1)(b): who is covered on a flight from a third country.
EN: "to passengers departing from an airport located in a third country to an airport situated in the territory of a
  Member State to which the Treaty applies, unless they received benefits or compensation and were given assistance in
  that third country, if the operating air carrier of the flight concerned is a Community carrier."
CS (OJ special edition ch. 07 vol. 008 p. 10; no CS corrigendum touches art. 3(1)(b)):
  "na cestující odlétající z letiště umístěného na území třetí země na letiště umístněné na území členského státu, na
  které se vztahuje Smlouva, pokud neobdrželi náhradu nebo odškodnění a nebyla jim poskytnuta pomoc v této třetí zemi
  a pokud je provozující letecký dopravce dopravcem Společenství."
  = covered IF they did not receive benefits or compensation AND were not given assistance.
Core Lean 4; shared lemmas WllLemmas.Versions, WllLemmas.DeMorganSlip (streams/lib).
-/
namespace RDLNO.EU261Art3r

open WllLemmas.Versions (Faithful)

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

theorem en_lo_faithful : Faithful enLo enHi enLo := fun c => ⟨id, en_lo_le_hi c⟩
theorem en_hi_faithful : Faithful enLo enHi enHi := fun c => ⟨en_lo_le_hi c, id⟩
theorem cs_lo_faithful : Faithful csLo csHi csLo := fun c => ⟨id, cs_lo_le_hi c⟩
theorem cs_hi_faithful : Faithful csLo csHi csHi := fun c => ⟨cs_lo_le_hi c, id⟩

/-! ## The witness, as one plain question
A passenger flies from an airport in a third country to an airport in a Member State on a Community carrier.
In the third country they were given assistance (meals, a hotel) but no benefits and no compensation.
Is the passenger within art. 3(1)(b)? EN: yes under every reading. CS: no under every reading. -/
def w : Case := ⟨true, false, false, true⟩

theorem answers : enLo w = true ∧ enHi w = true ∧ csLo w = false ∧ csHi w = false := by decide

theorem no_common_reading : ¬ ∃ R, Faithful enLo enHi R ∧ Faithful csLo csHi R :=
  WllLemmas.Versions.no_common_two_of_witness enLo enHi csLo csHi w (by decide) (by decide)

/-- Every case of the assisted-only profile, every pair of faithful readings: EN covers, CS does not. -/
theorem cs_drops_assisted : ∀ R S : Case → Bool, Faithful enLo enHi R → Faithful csLo csHi S →
    ∀ c : Case, c.route = true → c.asst = true → c.ben = false → c.comp = false → R c = true ∧ S c = false := by
  intro R S hR hS ⟨r, b, k, a⟩ hr ha hb hk
  simp only at hr ha hb hk
  subst hr ha hb hk
  refine ⟨(hR _).1 (by decide), ?_⟩
  cases hs : S ⟨true, false, false, true⟩
  · rfl
  · have := (hS _).2 hs
    exact absurd this (by decide)

/-- Bounds: the versions are FORCED apart (one's narrowest reading covers where the other's widest does not)
    exactly on the assisted-only profile, and only in the direction EN covers / CS does not. -/
theorem forced_exactly : ∀ c : Case,
    ((enLo c = true ∧ csHi c = false) ∨ (csLo c = true ∧ enHi c = false)) ↔
      (c.route = true ∧ c.asst = true ∧ c.ben = false ∧ c.comp = false) := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide

/-- Bounds: the versions are NOT forced to agree (neither both narrowest readings cover nor both widest exclude)
    exactly on the assisted-only profile and on the three profiles without assistance but with benefits and/or
    compensation. -/
theorem open_exactly : ∀ c : Case,
    ¬ ((enLo c = true ∧ csLo c = true) ∨ (enHi c = false ∧ csHi c = false)) ↔
      (c.route = true ∧ ((c.asst = true ∧ c.ben = false ∧ c.comp = false) ∨
                         (c.asst = false ∧ (c.ben = true ∨ c.comp = true)))) := by
  intro ⟨r, b, k, a⟩; revert r b k a; decide

/-- Readings: where the bounds do not force agreement, some pair of faithful readings parts. -/
theorem open_parts : ∀ c : Case, ¬ ((enLo c = true ∧ csLo c = true) ∨ (enHi c = false ∧ csHi c = false)) →
    ∃ R S : Case → Bool, Faithful enLo enHi R ∧ Faithful csLo csHi S ∧ R c ≠ S c := by
  intro c h
  by_cases h1 : enHi c = true ∧ csLo c = false
  · exact ⟨enHi, csLo, en_hi_faithful, cs_lo_faithful, by rw [h1.1, h1.2]; decide⟩
  · have h2 : enLo c = false ∧ csHi c = true := by
      revert h h1; obtain ⟨r, b, k, a⟩ := c; revert r b k a; decide
    exact ⟨enLo, csHi, en_lo_faithful, cs_hi_faithful, by rw [h2.1, h2.2]; decide⟩

/-- Readings: where the bounds force agreement, every pair of faithful readings agrees. -/
theorem agree_forced : ∀ c : Case, ((enLo c = true ∧ csLo c = true) ∨ (enHi c = false ∧ csHi c = false)) →
    ∀ R S : Case → Bool, Faithful enLo enHi R → Faithful csLo csHi S → R c = S c := by
  intro c h R S hR hS
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [(hR c).1 h1, (hS c).1 h2]
  · have e1 : R c = false := by
      cases hr : R c
      · rfl
      · have := (hR c).2 hr; rw [h1] at this; exact absurd this (by decide)
    have e2 : S c = false := by
      cases hs : S c
      · rfl
      · have := (hS c).2 hs; rw [h2] at this; exact absurd this (by decide)
    rw [e1, e2]

/-- Bound comparison only (narrowest with narrowest, widest with widest; not reading by reading): CS's narrowest
    coverage lies inside EN's narrowest, CS's widest inside EN's widest. -/
theorem cs_bounds_inside_en : ∀ c, (csLo c = true → enLo c = true) ∧ (csHi c = true → enHi c = true) := by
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
end RDLNO.EU261Art3r

#print axioms RDLNO.EU261Art3r.en_lo_le_hi
#print axioms RDLNO.EU261Art3r.cs_lo_le_hi
#print axioms RDLNO.EU261Art3r.en_lo_faithful
#print axioms RDLNO.EU261Art3r.en_hi_faithful
#print axioms RDLNO.EU261Art3r.cs_lo_faithful
#print axioms RDLNO.EU261Art3r.cs_hi_faithful
#print axioms RDLNO.EU261Art3r.answers
#print axioms RDLNO.EU261Art3r.no_common_reading
#print axioms RDLNO.EU261Art3r.cs_drops_assisted
#print axioms RDLNO.EU261Art3r.forced_exactly
#print axioms RDLNO.EU261Art3r.open_exactly
#print axioms RDLNO.EU261Art3r.open_parts
#print axioms RDLNO.EU261Art3r.agree_forced
#print axioms RDLNO.EU261Art3r.cs_bounds_inside_en
#print axioms RDLNO.EU261Art3r.cs_is_demorgan_slip
#print axioms WllLemmas.DeMorganSlip.slipped_le
#print axioms WllLemmas.DeMorganSlip.lost_exactly
#print axioms RDLNO.EU261Art3r.forced_iff
#print axioms RDLNO.EU261Art3r.or_control
