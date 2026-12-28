import Frame
import WllLemmas.NoRecipient
namespace RK
def total (f : District → Nat) := ((List.finRange 12).map f).sum
-- §§1,7 “valijate koguarv jagatakse arvuga 101”; exact divisibility
-- subdomain: no seats for largest remainders. Fixed Nov 1 registry through poll.
def seats (s : Profile) (d : District) := s.roll d / (total s.roll / 101)
def exactRoll (s : Profile) := 0 < total s.roll ∧ total s.roll % 101 = 0 ∧
  total (seats s) = 101 ∧ ∀ d, s.roll d % (total s.roll / 101) = 0
-- §29(3) “kuni kahe kandidaadi võrra”; §§37,39 one issued paper per participant.
def localOK (s : Profile) (d : District) := 1 ≤ seats s d + 2 ∧
  21*s.membersPerDistrict + 1 ≤ s.roll d ∧ castCount s d ≤ s.papers d ∧
  castCount s d ≤ s.roll d ∧ 0 < valid s d ∧ 0 < s.listVotes d ∧ 0 < s.personal d
-- §9 “kui seadusrikkumine mõjutas või võis mõjutada ... oluliselt”,
-- §73 “tunnistanud ... kehtetuks”; clean poll, no complaints or invalidation.
-- RKLS §11 “volitused peatuvad või lõpevad enne tähtaega”: no such event.
def clean (s : Profile) := s.materialBreach = false ∧ s.suspended = false
def ready (s : Profile) := running s ∧ marked s ∧ clean s ∧ exactRoll s ∧ ∀ d, localOK s d
-- §62(1)-(2) “ületab lihtkvoodi või on sellega võrdne”; exact cross products.
def direct (s : Profile) (d : District) (n : Nat) := valid s d ≤ n * seats s d
-- §62(3),(4) “üleriigiliselt kokku vähemalt 5 protsenti häältest”.
-- All parties have identical support by block construction; denominator may
-- even exclude every independent. No rounding assumption on simple quota.
def partyBase (s : Profile) := total (fun d => 21*s.listVotes d)
def bases (s : Profile) (b : Nat) := partyBase s ≤ b ∧ b ≤ total (castCount s)
def qualifies (s : Profile) (b : Nat) := 5*b ≤ 100*total s.listVotes
-- §62(3) “Nende erakondade ringkonnanimekirjades ...”; relax all sorting,
-- 75% and 10% calculations when eligible. Ineligible lists can win only
-- individually. k counts actual district winners, not a chosen party ranking.
def district (s : Profile) (b : Nat) (k : District → Nat) := ∀ d,
  (direct s d (s.personal d) → 1 ≤ k d) ∧
  (¬ qualifies s b → ¬ direct s d (s.listVotes d) → k d ≤ 1)
-- §62(4) “Valimisringkondades lihtkvoodi alusel jaotamata jäänud mandaadid
-- jaotatakse kompensatsioonimandaatidena nende erakondade vahel, kelle
-- kandidaadid kogusid üleriigiliselt kokku vähemalt 5 protsenti häältest.”
-- §9 “teha kindlaks ... valimistulemused”. The list records parties of
-- compensation awards. Allow ANY order, ignore all further §§62(5)-(8) caps,
-- divisors, ties and recipient restrictions, even allow repeats without limit.
def distribution (s : Profile) (b : Nat) (k : District → Nat) (aw : List Party) :=
  total k + aw.length = 101 ∧ (∀ _p ∈ aw, qualifies s b)
-- General obstruction on this symmetric family, all permitted district counts
-- and compensation choices. Counting below-gate district list awards as zero
-- is unnecessary if individual scores already cannot reach a quota.
/-- For every base b, admissible or not, against which the parties stay under five per cent. -/
theorem obstruction_any (s : Profile) (b : Nat) (k : District → Nat) (aw : List Party) (low : ¬ qualifies s b)
    (small : ∀ d, ¬ direct s d (s.listVotes d)) (localRule : district s b k)
    (assign : distribution s b k aw) : False := by
  have fail : 100*total s.listVotes < 5*b := Nat.lt_of_not_le low
  have each (d : District) := (localRule d).2 (Nat.not_le_of_gt fail) (small d)
  have bound (ds : List District) : (ds.map k).sum ≤ ds.length := by
    induction ds with
    | nil => simp
    | cons d ds ih => simp only [List.map_cons, List.sum_cons, List.length_cons]; have := each d; omega
  have cap : total k ≤ 12 := by simpa [total] using bound (List.finRange 12)
  have pos : 0 < aw.length := by have := assign.1; omega
  exact WllLemmas.NoRecipient.impossible (fun _ : Party => total s.listVotes) b 100 5
    (total s.listVotes) (fun _ => Nat.le_refl _) fail aw pos assign.2
theorem obstruction (s : Profile) (b : Nat) (k : District → Nat) (aw : List Party)
    (low : 100*total s.listVotes < 5*partyBase s) (hb : bases s b)
    (small : ∀ d, ¬ direct s d (s.listVotes d)) (localRule : district s b k)
    (assign : distribution s b k aw) : False :=
  obstruction_any s b k aw (by have := hb.1; unfold qualifies; omega) small localRule assign

/-- Exact, every poll: once the districts have their mandates, the 101 can be completed iff none is left over, or the parties
reach five per cent. The second case is the control: the same construction then succeeds. -/
theorem distribution_iff (s : Profile) (b : Nat) (k : District → Nat) :
    (∃ aw, distribution s b k aw) ↔ total k = 101 ∨ (total k < 101 ∧ Nonempty Party ∧ qualifies s b) := by
  constructor
  · rintro ⟨aw, len, all⟩
    cases aw with
    | nil => exact .inl (by simpa using len)
    | cons p _ => exact .inr ⟨by rw [List.length_cons] at len; omega, ⟨p⟩, all p List.mem_cons_self⟩
  · rintro (h | ⟨h, ⟨p⟩, q⟩)
    · exact ⟨[], by simpa using h, fun _ hp => nomatch hp⟩
    · exact ⟨List.replicate (101 - total k) p, by rw [List.length_replicate]; omega, fun _ _ => q⟩
#print axioms distribution_iff
end RK
#print axioms RK.obstruction
