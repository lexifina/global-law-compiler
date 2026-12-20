-- proof-id: pf-4ba5b40ff5f4
import WllLemmas.CappedFill
/-!
IMPROVER #20. Iceland Elections Act 112/2021 art 110 (unchanged through Lagasafn 158a,
1 Oct 2026) with art 9(2) (adjustment seats NW 1, NA 1, S 1, SV 2, RS 2, RN 2).
Point 2 registers two entries per list of an eligible party (art 110(1): at least 5 % of
valid votes nationally); an entry is used per seat (pt 3) and a district's entries close when
its seats are done (pt 5); pt 7 requires every adjustment seat to be allocated.
Exact: the duties can all be met iff in every district s_d <= 2 * (eligible lists there);
with s_d <= 2 this is: every district holding an adjustment seat has at least one list of an
eligible party, whatever its votes there (zero included).
-/
open WllLemmas.CappedFill
namespace Improver20

def caps (e : Nat) : List Nat := List.replicate e 2

theorem caps_sum : ∀ e : Nat, (caps e).sum = 2 * e
  | 0 => rfl
  | e + 1 => by
    have ih := caps_sum e
    simp only [caps, List.replicate_succ, List.sum_cons] at ih ⊢
    omega

/-- One district: s adjustment seats, e eligible lists with two register entries each. -/
theorem district_iff (s e : Nat) : (∃ xs, fills (caps e) xs s) ↔ s ≤ 2 * e := by
  rw [fills_iff, caps_sum]

/-- All districts (s, e): every adjustment seat placed iff each district fits. -/
theorem complete_iff (ds : List (Nat × Nat)) :
    (∀ d ∈ ds, ∃ xs, fills (caps d.2) xs d.1) ↔ ∀ d ∈ ds, d.1 ≤ 2 * d.2 := by
  constructor
  · intro h d hd; exact (district_iff _ _).1 (h d hd)
  · intro h d hd; exact (district_iff _ _).2 (h d hd)

/-- With at most two adjustment seats per district (art 9(2)) the cap never binds:
a district fits iff it has no seat or at least one eligible list. -/
theorem small_district (s e : Nat) (hs : s ≤ 2) : s ≤ 2 * e ↔ (s = 0 ∨ 0 < e) := by
  omega

-- Polls: each party = votes per district NW, NA, S, SV, RS, RN (none = no list there).
def seats : List Nat := [1, 1, 1, 2, 2, 2]
abbrev Party := List (Option Nat)
def pv (p : Party) : Nat := (p.map (fun o => o.getD 0)).sum
def total (ps : List Party) : Nat := (ps.map pv).sum
/-- art 110(1) 'a.m.k. fimm af hundraði': at least 5 %. -/
def eligible (T : Nat) (p : Party) : Bool := decide (T ≤ 20 * pv p)
def elist (ps : List Party) (d : Nat) : Nat :=
  (ps.filter (fun p => eligible (total ps) p && (p.getD d none).isSome)).length
def fits (ps : List Party) : Bool :=
  (List.range 6).all (fun d => decide (seats.getD d 0 ≤ 2 * elist ps d))

def nw (a : Nat) : Party := [some a, none, none, none, none, none]
def five (v : Nat) : Party := [none, some v, some v, some v, some v, some v]
def five0 (v : Nat) : Party := [some 0, some v, some v, some v, some v, some v]

/-- The lead's poll: A, B only in NW (4 000 each), C, D 16 000 in each other district. -/
def lead : List Party := [nw 4000, nw 4000, five 16000, five 16000]
example : total lead = 168000 ∧ elist lead 0 = 0 ∧ fits lead = false := by decide
/-- Pair 1: C also files a NW list and gets no vote there: the NW seat goes to it. -/
def leadC0 : List Party := [nw 4000, nw 4000, five0 16000, five 16000]
example : total leadC0 = 168000 ∧ elist leadC0 0 = 1 ∧ fits leadC0 = true := by decide
/-- Pair 2: A's NW vote at the 5 % edge (T = 164 000 + a): 8 631 fails, 8 632 passes. -/
example : fits [nw 8631, nw 4000, five 16000, five 16000] = false ∧
    fits [nw 8632, nw 4000, five 16000, five 16000] = true := by decide
/-- Pair 3: the same gap in a two-seat district (RN): two seats with no recipient. -/
def rn (a : Nat) : Party := [none, none, none, none, none, some a]
def notRN (v : Nat) : Party := [some v, some v, some v, some v, some v, none]
example : fits [rn 4000, rn 4000, notRN 16000, notRN 16000] = false ∧
    elist [rn 4000, rn 4000, notRN 16000, notRN 16000] 5 = 0 := by decide

end Improver20
#print axioms Improver20.district_iff
#print axioms Improver20.complete_iff
#print axioms Improver20.small_district
