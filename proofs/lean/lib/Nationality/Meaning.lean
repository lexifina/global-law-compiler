/-! Nationality at birth: the frozen meaning and claims (17 Dec 2026).

A birth case; each country's at-birth rules as clauses over one shared vocabulary (the vocabulary of
the Z3 partner z3-global, question q2); what it means for a set of countries to grant nationality;
and the claims a coverage checker must satisfy. Programs (checker, domain, representative map,
safeguard lister) are parameters here: this file fixes what they must mean before any of them is
written or proved. Nothing in this file reads a country's data. -/
namespace Natl

/-- A parent's nationality: a national of the country with code `c`, stateless, or the parent is
unknown (no legally established parent of that sex). -/
inductive PN where
  | nat (c : Nat)
  | stateless
  | unknown
  deriving DecidableEq, Repr

/-- One birth. Codes are country codes; any natural number is allowed, so countries outside the set
under study are included. -/
structure Case where
  m : PN            -- mother
  f : PN            -- father
  b : Nat           -- country where the child is born (or found)
  pm : Nat          -- country where the mother was born
  pf : Nat          -- country where the father was born
  married : Bool    -- the parents are married to each other
  paternity : Bool  -- paternity established other than by marriage (acknowledgement, judgment)
  mDesc : Bool      -- the mother holds her nationality by descent and was born abroad
  fDesc : Bool      -- the same for the father
  mRes : Bool       -- the mother is resident (as the rule requires) in the country of birth
  fRes : Bool       -- the same for the father
  reg : Bool        -- birth registered, or declaration made, within the period the law sets
  deriving DecidableEq, Repr

/-- The shared vocabulary of clauses (z3-global q2 names in brackets): born_in_X, M_nat, F_nat,
M_desc_abroad, F_desc_abroad, married, paternity, M_known, F_known, M_stateless, F_stateless, M_res,
F_res, M_born_X, F_born_X, foundling, registered, otherwise_stateless. -/
inductive Atom where
  | bornIn | mNat | fNat | mDescAbroad | fDescAbroad | married | paternity
  | mKnown | fKnown | mStateless | fStateless | mRes | fRes | mBornX | fBornX
  | foundling | registered | otherwise
  deriving DecidableEq, Repr

/-- A rule's condition: atoms joined by not, and, or. -/
inductive Cl where
  | atom (a : Atom)
  | tt
  | ff
  | neg (p : Cl)
  | conj (p q : Cl)
  | disj (p q : Cl)
  deriving DecidableEq, Repr

/-- One rule of one country: its condition, whether the reading marks it as an "otherwise
stateless" safeguard, and whether it is automatic (not discretionary). -/
structure Rule where
  sg : Bool
  auto : Bool
  cond : Cl
  deriving DecidableEq, Repr

structure Country where
  code : Nat
  rules : List Rule
  deriving DecidableEq, Repr

/-- Which rules count: safeguards, discretionary grants. -/
structure Opts where
  sg : Bool
  disc : Bool
  deriving DecidableEq, Repr

/-- What an atom says about the case `x`, read by the country with code `i`; `os` is "the child
would otherwise be stateless". A parent's descent-abroad status counts only for the country of that
parent's nationality; a parent who is a national of `i` by descent born abroad was not born in `i`. -/
def AtomP (i : Nat) (x : Case) (os : Prop) : Atom → Prop
  | .bornIn => x.b = i
  | .mNat => x.m = .nat i
  | .fNat => x.f = .nat i
  | .mDescAbroad => x.m = .nat i ∧ x.mDesc = true
  | .fDescAbroad => x.f = .nat i ∧ x.fDesc = true
  | .married => x.married = true
  | .paternity => x.paternity = true ∨ x.married = true
  | .mKnown => x.m ≠ .unknown
  | .fKnown => x.f ≠ .unknown
  | .mStateless => x.m = .stateless
  | .fStateless => x.f = .stateless
  | .mRes => x.b = i ∧ x.mRes = true
  | .fRes => x.b = i ∧ x.fRes = true
  | .mBornX => x.pm = i ∧ ¬ (x.m = .nat i ∧ x.mDesc = true)
  | .fBornX => x.pf = i ∧ ¬ (x.f = .nat i ∧ x.fDesc = true)
  | .foundling => x.b = i ∧ x.m = .unknown ∧ x.f = .unknown
  | .registered => x.reg = true
  | .otherwise => os

def Holds (i : Nat) (x : Case) (os : Prop) : Cl → Prop
  | .atom a => AtomP i x os a
  | .tt => True
  | .ff => False
  | .neg p => ¬ Holds i x os p
  | .conj p q => Holds i x os p ∧ Holds i x os q
  | .disj p q => Holds i x os p ∨ Holds i x os q

def Mentions (a : Atom) : Cl → Prop
  | .atom b => b = a
  | .tt => False
  | .ff => False
  | .neg p => Mentions a p
  | .conj p q => Mentions a p ∨ Mentions a q
  | .disj p q => Mentions a p ∨ Mentions a q

/-- A safeguard: marked so, or its condition speaks of "otherwise stateless". -/
def IsSg (r : Rule) : Prop := r.sg = true ∨ Mentions .otherwise r.cond

def Counts (o : Opts) (r : Rule) : Prop :=
  (o.sg = true ∨ ¬ IsSg r) ∧ (o.disc = true ∨ r.auto = true)

/-- Some country of the set grants by a rule that is not a safeguard. -/
def Plain (cs : List Country) (o : Opts) (x : Case) : Prop :=
  ∃ k ∈ cs, ∃ r ∈ k.rules, Counts o r ∧ ¬ IsSg r ∧ Holds k.code x False r.cond

/-- Some country of the set grants nationality at birth; "otherwise stateless" holds exactly when
no country of the set grants by a rule that is not a safeguard. -/
def Covered (cs : List Country) (o : Opts) (x : Case) : Prop :=
  ∃ k ∈ cs, ∃ r ∈ k.rules, Counts o r ∧ Holds k.code x (¬ Plain cs o x) r.cond

/-- A case that can happen: marriage needs two known parents and makes a separate paternity
finding idle; paternity needs a known father; descent abroad and residence need that parent. -/
def WF (x : Case) : Prop :=
  (x.married = true → x.m ≠ .unknown ∧ x.f ≠ .unknown ∧ x.paternity = false) ∧
  (x.paternity = true → x.f ≠ .unknown) ∧
  (x.mDesc = true → ∃ c, x.m = .nat c) ∧
  (x.fDesc = true → ∃ c, x.f = .nat c) ∧
  (x.mRes = true → x.m ≠ .unknown) ∧
  (x.fRes = true → x.f ≠ .unknown)

/-- `cs'` holds every rule of `cs`, for the same country (added countries or added rules). -/
def Sub (cs cs' : List Country) : Prop :=
  ∀ k ∈ cs, ∀ r ∈ k.rules, ∃ k' ∈ cs', k'.code = k.code ∧ r ∈ k'.rules

/-! Claims. `dom cs` is the finite list of cases the set distinguishes, `abs cs x` the
representative of a concrete case, `chk cs o` the checker's answer, `closers cs o x` the
safeguards (country code, rule index) that grant on x. -/

/-- C1, sound and complete over the domain: a case is returned exactly when it is in the domain,
can happen, and no country of the set grants. -/
def C1 (dom : List Country → List Case) (chk : List Country → Opts → List Case) : Prop :=
  ∀ cs o x, x ∈ chk cs o ↔ (x ∈ dom cs ∧ WF x ∧ ¬ Covered cs o x)

/-- C2, the domain is exhaustive: every case that can happen, anywhere, has a representative in
the domain that can happen and that the set covers exactly when it covers the case. -/
def C2 (dom : List Country → List Case) (abs : List Country → Case → Case) : Prop :=
  ∀ cs o x, WF x → abs cs x ∈ dom cs ∧ WF (abs cs x) ∧ (Covered cs o x ↔ Covered cs o (abs cs x))

/-- C3, the domain holds representatives only (each is its own representative). -/
def C3 (dom : List Country → List Case) (abs : List Country → Case → Case) : Prop :=
  ∀ cs x, x ∈ dom cs → abs cs x = x

/-- C4, adding countries or rules can only shrink the uncovered set (meaning level). -/
def C4 : Prop :=
  ∀ cs cs' o x, Sub cs cs' → Covered cs o x → Covered cs' o x

/-- C5, headline: for every case that can happen, anywhere, no country of the set grants exactly
when the checker returns its representative. -/
def C5 (abs : List Country → Case → Case) (chk : List Country → Opts → List Case) : Prop :=
  ∀ cs o x, WF x → (¬ Covered cs o x ↔ abs cs x ∈ chk cs o)

/-- C6, the checker's answer only shrinks when countries or rules are added. -/
def C6 (abs : List Country → Case → Case) (chk : List Country → Opts → List Case) : Prop :=
  ∀ cs cs' o x, Sub cs cs' → WF x → abs cs' x ∈ chk cs' o → abs cs x ∈ chk cs o

/-- C7, the safeguards that close a case: exactly the counted safeguard rules that grant. -/
def C7 (closers : List Country → Opts → Case → List (Nat × Nat)) : Prop :=
  ∀ cs o x c j, (c, j) ∈ closers cs o x ↔
    ∃ k ∈ cs, k.code = c ∧ ∃ r, k.rules[j]? = some r ∧ Counts o r ∧ IsSg r ∧
      Holds c x (¬ Plain cs o x) r.cond

end Natl
