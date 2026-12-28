-- proof-id: pf-f6f58420e283
import WllLemmas.AwardExact
/-!
RDLN-T lead 2 (19 Dec 2026). Republic of Korea, 공직선거법 (Public Official Election Act) art 189(1)-(3),
with art 21(1). Version in force 2026-10-23 (법률 제21577호).
Held: south-korea-law 법률/1994/공직선거법#art:189, #art:21.
Publisher: https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=285629&efYd=20261023&ancYnChk=0

-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact
namespace RDLNT.KR

/-- One party at a general election: `pr` its national valid votes in the PR election, `districts` the
district seats (지역구국회의원) it won. -/
structure Party where
  pr : Nat
  districts : Nat

/-- One general election (임기만료에 따른 선거): every party on the PR ballot. District seats may also be won by
non-party candidates, who are not recipients of PR seats. -/
structure Election where
  parties : List Party

/-- 189(1)(1) 「전국 유효투표총수」: the valid PR votes, all cast for parties. -/
def Election.base (e : Election) : Nat := (e.parties.map Party.pr).sum

/-- 189(1): 의석할당정당 = 「1. ... 전국 유효투표총수의 100분의 3 이상을 득표한 정당」 or
「2. ... 지역구국회의원선거에서 5 이상의 의석을 차지한 정당」. -/
def seatParty (e : Election) (q : Party) : Prop := passes 3 100 e.base q.pr ∨ 5 ≤ q.districts

/-- 21(1) 「지역구국회의원 254명과 비례대표국회의원 46명을 합하여 300명으로 한다」. -/
def districtSeats : Nat := 254
def prSeats : Nat := 46
def members : Nat := 300

/-- 189(1)-(3): 「비례대표국회의원의석은 ... 각 의석할당정당에 배분한다」, by 연동배분, 잔여배분 (「각 의석할당정당에
1석씩 배분」) or 조정 seats, shares of 「모든 의석할당정당의 득표수의 합계」, rounding and lot. Whatever the formula,
an allocation of k seats gives each party a count, uses up k, and gives seats only to 의석할당정당. -/
def Allocation (e : Election) (k : Nat) (ps : List (Party × Nat)) : Prop :=
  ps.map Prod.fst = e.parties ∧ Award (seatParty e) ps k

/-- General theorem, every election: if no party is a 의석할당정당, no allocation of k > 0 seats exists. -/
theorem no_allocation (e : Election) (none : ∀ q ∈ e.parties, ¬ seatParty e q) (k : Nat) (hk : 0 < k) :
    ¬ ∃ ps, Allocation e k ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (seatParty e) ps k hk ?_ haw
  intro x hx
  apply none
  rw [← hmap]
  exact List.mem_map.2 ⟨x, hx, rfl⟩

/-- Consequence: 0 PR seats, so at most the 254 district members of the 300 of art 21(1). -/
theorem filled_zero (e : Election) (none : ∀ q ∈ e.parties, ¬ seatParty e q) (k : Nat)
    (h : ∃ ps, Allocation e k ps) : k = 0 ∧ k < prSeats ∧ districtSeats + k < members := by
  have hk : k = 0 := Nat.eq_zero_of_not_pos (fun hpos => no_allocation e none k hpos h)
  subst hk
  exact ⟨rfl, by decide, by decide⟩

/-- Reachability of the vote condition, sharp: n ≥ 1 parties can all fall below 3 % iff n ≥ 34. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 3 100 vs.sum v) ↔ 34 ≤ n := by
  rw [allFail_iff 3 100 n]
  omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 3 100 vs.sum v) ↔ 34 ≤ n := all_below_exact n

/-- The equal election: n parties with c PR votes each and no district seat (every district won by a
non-party candidate). -/
def equalElection (n c : Nat) : Election := ⟨List.replicate n ⟨c, 0⟩⟩

theorem equal_base (n c : Nat) : (equalElection n c).base = n * c := by
  show ((List.replicate n (⟨c, 0⟩ : Party)).map Party.pr).sum = n * c
  rw [List.map_replicate, sum_rep]

theorem equal_none (n c : Nat) (hn : 34 ≤ n) (hc : 0 < c) :
    ∀ q ∈ (equalElection n c).parties, ¬ seatParty (equalElection n c) q := by
  intro q hq
  simp only [equalElection] at hq
  rw [List.eq_of_mem_replicate hq]
  intro h
  rcases h with h | h
  · have h' : 3 * (equalElection n c).base ≤ c * 100 := h
    rw [equal_base] at h'
    have : 34 * c ≤ n * c := Nat.mul_le_mul_right c hn
    omega
  · have h0 : 5 ≤ 0 := h
    omega

/-- Main result: with n ≥ 34 equal parties (any c > 0 PR votes) and no party district seat, no allocation of
any k > 0 PR seats exists. -/
theorem cannot_fill (n c : Nat) (hn : 34 ≤ n) (hc : 0 < c) (k : Nat) (hk : 0 < k) :
    ¬ ∃ ps, Allocation (equalElection n c) k ps :=
  no_allocation _ (equal_none n c hn hc) k hk

theorem cannot_fill_46 (n c : Nat) (hn : 34 ≤ n) (hc : 0 < c) :
    ¬ ∃ ps, Allocation (equalElection n c) prSeats ps :=
  cannot_fill n c hn hc prSeats (by decide)

/-- Base case: an election whose first party is a 의석할당정당 has an allocation. -/
theorem base (e : Election) (q : Party) (rest : List Party) (hq : e.parties = q :: rest)
    (h : seatParty e q) (k : Nat) : ∃ ps, Allocation e k ps :=
  ⟨(q, k) :: rest.map (fun w => (w, 0)),
   by simp only [List.map_cons]; rw [fst_pad, hq],
   award_of_pass (seatParty e) q rest k h⟩

/-- Base instance, item 1: one party of 3 PR votes and 33 of 2: 3·69 = 207 ≤ 300. -/
example : ∃ ps, Allocation ⟨⟨3, 0⟩ :: List.replicate 33 ⟨2, 0⟩⟩ prSeats ps :=
  base _ _ _ rfl (Or.inl (by show 3 * ((⟨3, 0⟩ :: List.replicate 33 (⟨2, 0⟩ : Party)).map Party.pr).sum ≤ 3 * 100; decide)) prSeats

/-- Base instance, item 2: a party under 3 % with 5 district seats. -/
example : ∃ ps, Allocation ⟨⟨1, 5⟩ :: List.replicate 34 ⟨1, 0⟩⟩ prSeats ps :=
  base _ _ _ rfl (Or.inr (by decide)) prSeats

/-- Instance: 34 parties of 800 000 PR votes each, all 254 districts won by non-party candidates. -/
example : ¬ ∃ ps, Allocation (equalElection 34 800000) prSeats ps :=
  cannot_fill_46 34 800000 (by decide) (by decide)

/-- Exact, every election and every k: k seats can be allocated iff k = 0 or some party is a 의석할당정당. -/
theorem allocation_iff (e : Election) (k : Nat) :
    (∃ ps, Allocation e k ps) ↔ k = 0 ∨ ∃ q ∈ e.parties, seatParty e q :=
  award_map_iff (seatParty e) e.parties k

/-- Exact on equal elections without party district seats: possible iff n ≤ 33. The planted fault is the election one
party short of the threshold: the seats can be given. -/
theorem equal_iff (n c k : Nat) (hn : 0 < n) (hc : 0 < c) (hk : 0 < k) :
    (∃ ps, Allocation (equalElection n c) k ps) ↔ n ≤ 33 := by
  rw [allocation_iff, or_iff_right (Nat.ne_of_gt hk)]
  constructor
  · rintro ⟨q, hq, h⟩
    exact Nat.le_of_not_lt fun hlt => equal_none n c hlt hc q hq h
  · intro h
    refine ⟨⟨c, 0⟩, List.mem_replicate.2 ⟨by omega, rfl⟩, Or.inl ?_⟩
    rw [equal_base]
    exact (equal_passes_iff 3 100 n c hc).2 (by omega)

end RDLNT.KR
#print axioms RDLNT.KR.no_allocation
#print axioms RDLNT.KR.filled_zero
#print axioms RDLNT.KR.all_below_iff
#print axioms RDLNT.KR.cannot_fill_46
#print axioms RDLNT.KR.base
#print axioms RDLNT.KR.allocation_iff
#print axioms RDLNT.KR.equal_iff
