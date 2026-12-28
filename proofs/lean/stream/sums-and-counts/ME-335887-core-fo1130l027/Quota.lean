-- proof-id: pf-46d040dcc185
import WllLemmas.CoverFour
namespace ME2014
-- One row per block of identically labelled units of the scheduled core.
structure Block where
  units : Nat
  valid : Bool
  treaty : Bool
  fresh : Bool
  emp : Bool
  cross : Bool
  ordinary : Bool
  seasonal : Bool
  empProject : Bool
  service : Bool
  serviceProject : Bool

def wt (p : Block → Bool) (b : Block) := if p b then b.units else 0
def qty (xs : List Block) (p : Block → Bool) := (xs.map (wt p)).sum
-- 54/13 arts 1,7 'za 2014. godinu', 'od 1. januara 2014'; 37/14 art 4
-- 'osmog dana od dana objavljivanja' (published 5 September, Gazette 37/14).
-- September day, snapshot of promulgated figures, not execution history.
def applies (year day : Nat) := year = 2014 ∧ 5 + 8 ≤ day ∧ day ≤ 30
-- 54/13 arts 2-4 '19.500', 'izdvaja se 1.000', 'može dodatno'
-- '18.500 radnih dozvola', 'važeće radne dozvole 3.000', 'međunarodnih ugovora ... 100',
-- 'nove radne dozvole 15.400'. Core only; no reserve call required.
def core (xs : List Block) :=
  qty xs (fun _ => true) = 18500 ∧ qty xs (fun _ => true) + 1000 = 19500 ∧
  qty xs Block.valid = 3000 ∧ qty xs Block.treaty = 100 ∧ qty xs Block.fresh = 15400
-- Art 3 via 37/14 art 1: '17.450 za' zapošljavanje, '1.050 za' prekogranične,
-- 'od 11.500', 'od 250' twice; art 5 via art 3 '5.500', '3.400', '1.200', '1.400'.
def purposes (xs : List Block) :=
  qty xs Block.emp = 17450 ∧ qty xs Block.cross = 1050 ∧
  qty xs Block.seasonal = 11500 ∧ qty xs Block.seasonal = 5500 + 3400 + 1200 + 1400 ∧
  qty xs Block.empProject = 250 ∧ qty xs Block.serviceProject = 250
-- Art 4 'U okviru kvote iz člana 3 stav 1 ... nove radne dozvole 15.400 i to:'
-- Each service label ('prekogranične usluge') is counted inside the outer service pool.
-- Other inclusions retained only where needed; no disjointness or priority assumptions.
def linked (b : Block) :=
  (b.fresh → (b.ordinary || b.seasonal || b.empProject || b.service || b.serviceProject) = true) ∧
  ((b.service || b.serviceProject) = true → b.cross = true) ∧
  ((b.ordinary || b.seasonal || b.empProject) = true → b.emp = true)
-- Art 4 via 37/14 art 2: 'zapošljavanje stranaca 2.500', seasonal '11.500',
-- 'usluge stranaca 900', two 'projekata Vlade Crne Gore 250'.
-- Relax to upper bounds on employment rows; service quantities need not be used at all.
def breakdown (xs : List Block) :=
  (∀ b ∈ xs, linked b) ∧ qty xs Block.ordinary ≤ 2500 ∧
  qty xs Block.seasonal ≤ 11500 ∧ qty xs Block.empProject ≤ 250
-- Concrete disjoint schedules: first valid, then treaty, then five new groups.
def plan (a s : Nat) : List Block := [
  ⟨3000,true,false,false,true,false,false,false,false,false,false⟩,
  ⟨100,false,true,false,true,false,false,false,false,false,false⟩,
  ⟨a,false,false,true,true,false,true,false,false,false,false⟩,
  ⟨11500,false,false,true,true,false,false,true,false,false,false⟩,
  ⟨s,false,false,true,false,true,false,false,false,true,false⟩,
  ⟨250,false,false,true,true,false,false,false,true,false,false⟩,
  ⟨250,false,false,true,false,true,false,false,false,false,true⟩]
theorem entry : applies 2014 13 ∧ core (plan 2600 800) ∧ purposes (plan 2600 800) := by
  simp [applies, core, purposes, plan, qty, wt]
theorem newOnly : core (plan 2500 900) ∧ breakdown (plan 2500 900) ∧
    qty (plan 2500 900) Block.service = 900 ∧ qty (plan 2500 900) Block.serviceProject = 250 := by
  simp [core, breakdown, linked, plan, qty, wt]
/-- `breakdown` with another figure n for the first employment row. -/
def breakdownWith (n : Nat) (xs : List Block) :=
  (∀ b ∈ xs, linked b) ∧ qty xs Block.ordinary ≤ n ∧
  qty xs Block.seasonal ≤ 11500 ∧ qty xs Block.empProject ≤ 250
theorem needs (n : Nat) (xs : List Block)
    (h : core xs) (p : purposes xs) (q : breakdownWith n xs) : 2600 ≤ n := by
  obtain ⟨_,_,_,_,total⟩ := h
  obtain ⟨_,pool,_,_,_,_⟩ := p
  obtain ⟨link,ordinary,seasonal,project⟩ := q
  have cover := WllLemmas.coverFour xs (wt Block.fresh) (wt Block.ordinary)
    (wt Block.seasonal) (wt Block.empProject) (wt Block.cross) (by
      intro b hb
      obtain ⟨hn,hc,_⟩ := link b hb
      simp only [Bool.or_eq_true] at hn hc
      unfold wt
      by_cases hf : b.fresh = true
      · rw [ite_eq_left hf]
        rcases hn hf with (((a|a)|a)|a)|a
        · rw [ite_eq_left a]; omega
        · rw [ite_eq_left a]; omega
        · rw [ite_eq_left a]; omega
        · rw [ite_eq_left (hc (.inl a))]; omega
        · rw [ite_eq_left (hc (.inr a))]; omega
      · rw [ite_eq_right hf]; omega)
  unfold qty at total pool ordinary seasonal project
  omega
theorem conflict (xs : List Block)
    (h : core xs) (p : purposes xs) (q : breakdown xs) : False :=
  absurd (needs 2500 xs h p q) (by decide)
/-- Exact: the figures of arts 2 to 4 can be met together iff the row for employment is at least 2,600. The published
2,500 is one hundred short; 2,600 is the smallest figure that works. -/
theorem fits_iff (n : Nat) : (∃ xs, core xs ∧ purposes xs ∧ breakdownWith n xs) ↔ 2600 ≤ n := by
  refine ⟨fun ⟨xs, h, p, q⟩ => needs n xs h p q, fun h => ⟨plan 2600 800, entry.2.1, entry.2.2, ?_⟩⟩
  simpa [breakdownWith, linked, plan, qty, wt] using h
theorem witness : applies 2014 13 ∧ ¬ ∃ xs, core xs ∧ purposes xs ∧ breakdown xs := by
  refine ⟨entry.1, ?_⟩
  rintro ⟨xs,h,p,q⟩
  exact conflict xs h p q
#print axioms entry
#print axioms newOnly
#print axioms conflict
#print axioms witness
#print axioms fits_iff
end ME2014
