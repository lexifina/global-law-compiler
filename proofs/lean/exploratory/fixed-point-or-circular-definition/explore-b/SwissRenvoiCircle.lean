-- proof-id: pf-0edd7ee4f29c
/-!
# A foreign-court renvoi circle and the 2025 Swiss fix (EXPLORE-B, card 02)

A Swiss national dies with last domicile in state P. P's succession rule points to the
law of nationality (Swiss law). Switzerland's rule for a person domiciled abroad points
to "das Recht, auf welches das Kollisionsrecht des Wohnsitzstaates verweist".

`dC` : the substantive law a Swiss authority ends up applying.
`dP` : the substantive law an authority of P ends up applying.

Partner (P) types, by the wording of their renvoi rule:
* `none`  no renvoi: P applies Swiss substantive law.
* `synBack` AT IPRG s. 5(2) style: "Verweist die fremde Rechtsordnung zurueck, so sind die
   oesterreichischen Sachnormen ... anzuwenden" -- any Swiss rule that points at P's legal
   order (as every Swiss rule here does) counts as a reference back.
* `semBack` JP Tsusokuho art. 41 "その国の法に従えば日本法によるべきときは、日本法による"
   (if under that law Japanese law is to govern); LI IPRG art. 5(1) "wenn die
   Verweisungsnormen des fremden Rechtes das liechtensteinische Recht fuer massgebend
   erklaeren": P applies its own law iff Swiss law, all told, designates P's law.
* `court` P applies whatever the Swiss authority would apply.

Swiss variants:
* `old91`  former art. 91(1) (to 31.12.2024): dC = dP (the domicile court's answer).
* `new90broad` art. 90(2) since 1.1.2025, second sentence "Verweist dieses auf das
   schweizerische Kollisionsrecht zurueck, ist das materielle Erbrecht des Wohnsitzstaates
   anzuwenden", read as covering every partner that looks at Swiss conflict rules.
* `new90narrow` the same sentence read as covering only whole-law references (synBack,
   court), treating semBack partners as "Sachnormverweisung with an exception".
-/

inductive L | C | P deriving DecidableEq, Repr
inductive Partner | none | synBack | semBack | court deriving DecidableEq, Repr
inductive Swiss | old91 | new90broad | new90narrow deriving DecidableEq, Repr

def partnerRule : Partner → L → L
  | .none,    _  => .C
  | .synBack, _  => .P              -- the Swiss rule always names P's legal order
  | .semBack, dC => if dC = .P then .P else .C
  | .court,   dC => dC

def looksAtSwissConflictRules : Partner → Bool
  | .none => false | _ => true
def wholeLawReference : Partner → Bool
  | .synBack => true | .court => true | _ => false

def swissRule : Swiss → Partner → L → L
  | .old91,       _, dP => dP
  | .new90broad,  p, dP => if looksAtSwissConflictRules p then .P else dP
  | .new90narrow, p, dP => if wholeLawReference p then .P else dP

def Consistent (s : Swiss) (p : Partner) (dC dP : L) : Prop :=
  dC = swissRule s p dP ∧ dP = partnerRule p dC

instance (s p dC dP) : Decidable (Consistent s p dC dP) := by
  unfold Consistent; exact inferInstance

def sols (s : Swiss) (p : Partner) : List (L × L) :=
  [(L.C, L.C), (L.C, L.P), (L.P, L.C), (L.P, L.P)].filter (fun q => decide (Consistent s p q.1 q.2))

/-- `sols` misses nothing: it lists every pair of answers both sides agree on. -/
theorem sols_complete (s : Swiss) (p : Partner) (dC dP : L) : Consistent s p dC dP ↔ (dC, dP) ∈ sols s p := by
  cases s <;> cases p <;> cases dC <;> cases dP <;> decide

def partners : List Partner := [.none, .synBack, .semBack, .court]

/-- Former art. 91(1): one answer against `none`/`synBack` partners, two (Swiss law and the
domicile law, each agreed by both sides) against `semBack` and `court` partners. -/
theorem old_rule :
    sols .old91 .none = [(.C, .C)] ∧ sols .old91 .synBack = [(.P, .P)] ∧
    sols .old91 .semBack = [(.C, .C), (.P, .P)] ∧ sols .old91 .court = [(.C, .C), (.P, .P)] := by
  decide

/-- Art. 90(2) (2025), broad reading: exactly one answer against every partner type, and it
is the answer the domicile authority also gives (decisional harmony). -/
theorem new_broad_every (p : Partner) : (sols .new90broad p).length = 1 ∧ ∀ q ∈ sols .new90broad p, q.1 = q.2 := by
  cases p <;> decide

theorem new_broad_unique_and_harmonious :
    ∀ p ∈ partners, (sols .new90broad p).length = 1 ∧
      ∀ q ∈ sols .new90broad p, q.1 = q.2 := fun p _ => new_broad_every p

/-- Narrow reading: the circle survives exactly for `semBack` partners (JP art. 41, LI art. 5(1)). -/
theorem new_narrow :
    sols .new90narrow .semBack = [(.C, .C), (.P, .P)] ∧
    ∀ p ∈ partners, p ≠ .semBack → (sols .new90narrow p).length = 1 := by decide

#print axioms old_rule
#print axioms new_broad_unique_and_harmonious
#print axioms new_narrow
#print axioms sols_complete
