-- proof-id: pf-03ea5268b8a4
import WllLemmas.AwardExact
/-!
RDLN-T lead 1 (19 Dec 2026). Taiwan, 公職人員選舉罷免法 (Civil Servants Election and Recall Act) art 67(2),
with 中華民國憲法增修條文 (Additional Articles of the Constitution) art 4.
Held: taiwan-law law/1980/D0020010#art:67, constitution/1991/A0000002#art:4.
Publisher: https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=D0020010&flno=67 (act 修正日期 民國115年07月01日).

-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact
namespace RDLNT.TW

/-- One at-large election (全國不分區及僑居國外國民立法委員選舉): art 63 「圈選一政黨」, one party vote per
elector. `parties`: the votes of every registered party list (any number of parties). -/
structure Poll where
  parties : List Nat

/-- Base of the gate: all party votes. Art 4 「獲得百分之五以上政黨選舉票」; 67(2)(1) 「各政黨得票數相加之和」. -/
def Poll.base (p : Poll) : Nat := p.parties.sum

/-- 67(2)(5) 「各該政黨之得票比率未達百分之五以上者，不予分配當選名額；其得票數不列入第一款計算。」:
a party may be distributed seats only if its votes reach 5/100 of the base (exact comparison). -/
def counted (p : Poll) (v : Nat) : Prop := passes 5 100 p.base v

/-- Art 4(1)(3) 「全國不分區及僑居國外國民共三十四人」 (應選名額 of 67(2)(2)). -/
def atLarge : Nat := 34
/-- Art 4(1) 「立法院立法委員自第七屆起一百一十三人」. -/
def legislators : Nat := 113

/-- 67(2)(1)-(3): shares of the counted sum, integer parts, then 「如有剩餘名額，應 ... 依序分配剩餘名額」, lots.
Whatever the shares, rounding (67(2)(6)), remainder order, lot or women's half rule, a distribution of k seats
gives each party a count, uses up k, and (67(2)(5)) gives seats only to counted parties. -/
def Distribution (p : Poll) (k : Nat) (ps : List (Nat × Nat)) : Prop :=
  ps.map Prod.fst = p.parties ∧ Award (counted p) ps k

/-- General theorem, every election: if every party is below 5 %, no distribution of k > 0 seats exists. -/
theorem no_distribution (p : Poll) (low : ∀ v ∈ p.parties, ¬ counted p v) (k : Nat) (hk : 0 < k) :
    ¬ ∃ ps, Distribution p k ps := by
  rintro ⟨ps, hmap, haw⟩
  refine no_award (counted p) ps k hk ?_ haw
  intro e he
  apply low
  rw [← hmap]
  exact List.mem_map.2 ⟨e, he, rfl⟩

/-- Consequence: any lawful distribution then fills 0 at-large seats, short of the 34 of art 4. -/
theorem filled_zero (p : Poll) (low : ∀ v ∈ p.parties, ¬ counted p v) (k : Nat)
    (h : ∃ ps, Distribution p k ps) : k = 0 ∧ k < atLarge ∧ legislators - atLarge + k < legislators := by
  have hk : k = 0 := Nat.eq_zero_of_not_pos (fun hpos => no_distribution p low k hpos h)
  subst hk
  exact ⟨rfl, by decide, by decide⟩

/-- Reachability, sharp: n ≥ 1 parties can all fall below 5 % iff n ≥ 21. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 5 100 vs.sum v) ↔ 21 ≤ n := by
  rw [allFail_iff 5 100 n]
  omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 5 100 vs.sum v) ↔ 21 ≤ n := all_below_exact n

/-- The equal election: n parties with c votes each. -/
def equalPoll (n c : Nat) : Poll := ⟨List.replicate n c⟩

theorem equal_low (n c : Nat) (hn : 21 ≤ n) (hc : 0 < c) :
    ∀ v ∈ (equalPoll n c).parties, ¬ counted (equalPoll n c) v := by
  intro v hv
  simp only [equalPoll] at hv
  rw [List.eq_of_mem_replicate hv]
  show ¬ 5 * (List.replicate n c).sum ≤ c * 100
  rw [sum_rep]
  have : 21 * c ≤ n * c := Nat.mul_le_mul_right c hn
  omega

/-- Main result: with n ≥ 21 equal parties (any c > 0 votes) no distribution of any k > 0 seats exists. -/
theorem cannot_fill (n c : Nat) (hn : 21 ≤ n) (hc : 0 < c) (k : Nat) (hk : 0 < k) :
    ¬ ∃ ps, Distribution (equalPoll n c) k ps :=
  no_distribution _ (equal_low n c hn hc) k hk

theorem cannot_fill_34 (n c : Nat) (hn : 21 ≤ n) (hc : 0 < c) :
    ¬ ∃ ps, Distribution (equalPoll n c) atLarge ps :=
  cannot_fill n c hn hc atLarge (by decide)

/-- Base case (before the conflict): an election whose first party reaches 5 % has a distribution. -/
theorem base (p : Poll) (v : Nat) (rest : List Nat) (hv : p.parties = v :: rest) (h : counted p v)
    (k : Nat) : ∃ ps, Distribution p k ps :=
  ⟨(v, k) :: rest.map (fun w => (w, 0)),
   by simp only [List.map_cons]; rw [fst_pad, hv],
   award_of_pass (counted p) v rest k h⟩

/-- Base instance: one party of five votes and 20 of four: 5·85 = 425 ≤ 500. -/
example : ∃ ps, Distribution ⟨5 :: List.replicate 20 4⟩ atLarge ps :=
  base _ 5 _ rfl (by show 5 * (5 :: List.replicate 20 4).sum ≤ 5 * 100; decide) atLarge

/-- Instance: 21 parties of 600 000 votes each. -/
example : ¬ ∃ ps, Distribution (equalPoll 21 600000) atLarge ps :=
  cannot_fill_34 21 600000 (by decide) (by decide)

/-- Exact, every election and every k: k seats can be given out iff k = 0 or some list passes the gate. -/
theorem distribution_iff (p : Poll) (k : Nat) : (∃ ps, Distribution p k ps) ↔ k = 0 ∨ ∃ v ∈ p.parties, counted p v :=
  award_map_iff (counted p) p.parties k

/-- Exact on equal polls: with n ≥ 1 recipients of c > 0 votes each, it is possible iff n ≤ 20. The planted fault is
the poll one recipient short of the threshold: the seats can be given. -/
theorem equal_iff (n c k : Nat) (hn : 0 < n) (hc : 0 < c) (hk : 0 < k) :
    (∃ ps, Distribution (equalPoll n c) k ps) ↔ n ≤ 20 := by
  have e : (equalPoll n c).base = n * c := sum_rep n c
  rw [distribution_iff, or_iff_right (Nat.ne_of_gt hk)]
  constructor
  · rintro ⟨v, hv, h⟩
    obtain rfl : v = c := List.eq_of_mem_replicate hv
    have := (equal_passes_iff 5 100 n v hc).1 (e ▸ h)
    omega
  · intro h
    refine ⟨c, List.mem_replicate.2 ⟨by omega, rfl⟩, ?_⟩
    unfold counted
    rw [e]
    exact (equal_passes_iff 5 100 n c hc).2 (by omega)

end RDLNT.TW
#print axioms RDLNT.TW.no_distribution
#print axioms RDLNT.TW.filled_zero
#print axioms RDLNT.TW.all_below_iff
#print axioms RDLNT.TW.cannot_fill_34
#print axioms RDLNT.TW.base
#print axioms RDLNT.TW.distribution_iff
#print axioms RDLNT.TW.equal_iff
