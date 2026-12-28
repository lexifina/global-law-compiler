-- proof-id: pf-be7d49eebcba
-- ZA Act 1 of 2023 s21, substituted Schedule 1A. Conditional two-party return.
-- 1(a) "Half the seats"; 1(b) "half the seats ... compensatory seats".
def assembly := 400
def capacity := assembly / 2
-- 4 "fixed number of seats reserved for each region"; assumed split, not actual.
-- 1(a) "nine regions". P wins all votes in first; Q all in each other region.
def otherRegions := [22,24,24,24,24,24,24,24]
def regions := 10 :: otherRegions
-- 13(1) "separate ballot papers". Identical vote counts on each, no independents.
def votes (n : Nat) := 1000 * n
def p := 2 * votes 10
def q := 2 * votes otherRegions.sum
-- 3(2) "such number of names on each list as the party may determine";
-- 3(3) "must together not contain more names than the number of seats".
-- All names distinct. One name per losing region, n per winning region.
def pNames := 5
def qNames := 205
-- 5(a,b) "number of seats, plus one"; "result plus one, disregarding fractions".
-- 6(a) "total number of seats in the National Assembly, plus one".
def quota (v seats : Nat) := v / (seats + 1) + 1
-- 5(c) "dividing the total number of votes cast in favour ... by the quota".
def regional (n : Nat) := votes n / quota (votes n) n
-- 5(h,i) "aggregate ... for the various regions"; no regional deficit.
def pReg := regional 10
def qReg := (otherRegions.map regional).sum
-- 6(b,d) "both the regional and compensatory ballots"; "must be reduced by
-- the number of seats allocated to it in terms of item 5(i)".
def initial (v : Nat) := v / quota (p+q) assembly
def pComp := initial p - pReg
def qComp := initial q - qReg
-- 7(1) "forfeits a number of seats equal to the deficit". 15 "may not
-- supplement a list ... prior to the designation of representatives".
def lost := pComp - pNames
-- 7(4)(a) "minus the number of such seats forfeited by it, becomes its
-- final allocation of the seats referred to in item 1(b)".
def fixedP := pComp - lost
-- 7(4)(b) "minus the number of seats finally allocated to the said party
-- in terms of paragraph (a)". No independent seats. NOT all of P's seats.
def deducted := fixedP
-- 7(4)(b,c) "minus the number of votes cast nationally on both ... ballots
-- in favour of the party"; "result plus one, disregarding fractions".
def revisedQuota := quota (p+q-p) (assembly-deducted)
-- 7(4)(a,d) "must be disregarded"; Q alone divides by "the amended quota".
def grossQ := q / revisedQuota
-- 7(4)(f) "reduced by the number of seats finally allocated to it in terms
-- of item 5(i)". 7(5) repeats only on insufficient names.
def finalQ := grossQ - qReg
-- 5(d),6(c),7(4)(e) "seats not absorbed": no remainder at ANY stage.
theorem return_checked : regions.length = 9 ∧ regions.sum = capacity ∧
    10 + otherRegions.length + pNames ≤ assembly ∧
    otherRegions.sum + 1 + qNames ≤ assembly ∧
    regions.map regional = regions ∧ pReg = 10 ∧ qReg = 190 ∧
    initial p + initial q = assembly ∧ pComp = 10 ∧ qComp = 190 ∧
    qComp ≤ qNames ∧ lost = 5 ∧ fixedP = pNames := by decide
-- Even before any surplus award, Q's final compensatory count plus P's
-- cannot fit the statutory half. Check subtraction and no further deficit.
theorem over_capacity : grossQ + deducted = assembly ∧ qReg ≤ grossQ ∧
    finalQ ≤ qNames ∧ fixedP + finalQ > capacity := by decide
#print axioms return_checked
#print axioms over_capacity

/-- General: C seats in each half, regional seats pR + qR = C, a party whose final compensatory allocation is f after a
forfeit, and the other party's gross allocation g + f = 2 C. The compensatory half then holds C + pR seats, so it is
over capacity iff the forfeiting party won any regional seat (the planted fault is pR = 0). -/
theorem excess_iff (C pR qR f g : Nat) (reg : pR + qR = C) (all : g + f = 2 * C) (cover : qR ≤ g) :
    f + (g - qR) = C + pR ∧ (C < f + (g - qR) ↔ 0 < pR) := by omega
theorem excess_here : fixedP + finalQ = capacity + pReg :=
  (excess_iff capacity pReg qReg fixedP grossQ (by decide) (by decide) (by decide)).1
#print axioms excess_iff
#print axioms excess_here
