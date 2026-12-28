import Regions
namespace AL
-- 63 “një parti politike”; “mund të jetë edhe një shtetas” optional,
-- here only standalone nonincumbent parties. 66 “emër ose emblemë ... të ngjashme”;
-- 8580:12 “Inicialet dhe emblemat ... nuk duhet të përputhen”: party index
-- also enumerates mutually distinctive registered names, initials and logos.
abbrev Party := Fin 101
-- 68 “jo më pak se 5 000 zgjedhës në shkallë kombëtare”; 72(d) “zonës përkatëse”:
-- even locally 7 x 720 electors. First 3000 in county zero also founding members.
-- 71 “personalisht ... fotokopjen ... 5 për qind”: all sign in person with
-- full details, phone & signed valid ID copy; every sample passes.
abbrev Sign := Fin 7 × Fin 720
def signer (d : County) (p : Party) (s : Sign) : Person :=
  (d, ⟨7*p.val+s.1.val, by omega⟩, ⟨s.2.val, by omega⟩)
theorem signatures (d e : County) (p q : Party) (s t : Sign)
    (h : signer d p s = signer e q t) : d = e ∧ p = q ∧ s = t := by
  simp [signer, Fin.ext_iff, Prod.ext_iff] at h ⊢
  omega
-- 8580:7 “parimet demokratike”, 9 “gjykatën e shkallës së parë të rrethit të Tiranës”,
-- 10 “3 000 anëtarë themelues”, 11 “dokumentet për regjistrimin”, 13 “brenda 30 ditëve”,
-- 26 “nën numrin minimal”; parties formed years before with statutory minimum 3000.
-- EC64 “vërtetimin ... specimenin ... deklaratën”, 72 “të nënshkruar nga kryetari”,
-- “deklarimin e kandidatit”, 73 “verifikon rregullsinë”. Documents as input facts.
structure Filing where
  founders : Nat
  retained : Nat
  tiranaDays : Nat
  prohibitedGrounds : Bool
  foundingDocs : Bool
  dissolved : Bool
  certificateAndDetails : Bool
  integrityDeclaration : Bool
  personalSignaturesAndIDs : Bool
  signedListsIDsAndConsent : Bool
  verifiedPercent : Nat
  publicReviewAndPublication : Bool
def complete (f : Filing) : Prop :=
  3000 ≤ f.retained ∧ f.retained ≤ f.founders ∧ f.founders ≤ 7*720 ∧
  f.tiranaDays ≤ 30 ∧ f.prohibitedGrounds = false ∧ f.foundingDocs = true ∧
  f.dissolved = false ∧ f.certificateAndDetails = true ∧ f.integrityDeclaration = true ∧
  5000 ≤ 7*720 ∧ 5000 ≤ 12*7*720 ∧ f.personalSignaturesAndIDs = true ∧
  f.signedListsIDsAndConsent = true ∧ f.verifiedPercent = 5 ∧ f.publicReviewAndPublication = true
def papers : Filing := ⟨3000,3000,20,false,true,false,true,true,true,true,5,true⟩
-- 67 “rendit shifror, duke filluar nga numri një”, “pjesëtuar për tre”, “0,5”,
-- “e barabartë me numrin e mandateve”, “rendit alfabetik të mbiemrit”:
-- zero-based i has printed number i+1 or surname rank i+1. Const64 “dy të tretat”.
def fixed (m : Nat) := (m+1)/3
def extent (m : Nat) (pref : Bool) := if pref then m else fixed m
-- 67(6) “një në çdo tre emra”; 175 “refuzimin e listës”; minority first in each triple.
def minority (i : Nat) := if i%3 = 0 then 1 else 0
theorem triples (i : Nat) : minority i + minority (i+1) + minority (i+2) = 1 := by
  unfold minority; repeat' first | split | omega
-- Const68 “vetëm për një nga subjektet”; 67(4,5) “zonë zgjedhore tjetër”,
-- “nuk mund të jetë njëkohësisht”: rows 720..735 in centre p of each county.
abbrev Slot := County × Party × Bool × Fin 12
def candidate (x : Slot) : Person :=
  (x.1, ⟨x.2.1.val, by omega⟩,
    ⟨720 + (if x.2.2.1 then 4 else 0) + x.2.2.2.val, by split <;> omega⟩)
def used (x : Slot) := x.2.2.2.val < extent (seats x.1) x.2.2.1
theorem uniqueSlot (x y : Slot) (a : used x) (b : used y)
    (eq : candidate x = candidate y) : x = y := by
  rcases x with ⟨d,p,i,k⟩; rcases y with ⟨e,q,j,l⟩
  have hd := exactDistricts.2.2.2 d; have he := exactDistricts.2.2.2 e
  cases i <;> cases j <;>
    simp [used, extent, fixed, candidate, Prod.ext_iff, Fin.ext_iff] at a b eq ⊢ <;> omega
-- 4 “30 për qind” lists also clear this proportion; administrative quotas external.
def room (m : Nat) := fixed m = 4 ∧ extent m true = m ∧ m ≤ 12 ∧
  2*(fixed m + m) ≤ 3*m ∧ 30*m ≤ 100*((m+2)/3) ∧ 30*fixed m ≤ 100*((fixed m+2)/3)
#print axioms signatures
#print axioms triples
#print axioms uniqueSlot
end AL
