-- proof-id: pf-b8a70b12dad2
import WllLemmas.AwardExact
/-!
RDLN-Q lead 1 (19 Dec 2026). Austria, Nationalrats-Wahlordnung 1992 (NRWO): third Ermittlungsverfahren.
Held keys p:002gm1pb4 (§107), p:002gm5ddf (§96), p:002gm5e86 (§97), p:002gm1f2c (§100), p:002gm1gbd (§101),
p:002gm1da4 (§1). Publisher RIS: §107 NOR40250868 (in force 2024-01-01, wording checked 19 Dec 2026 = held),
§96 NOR40250866, §97 NOR12013994, §100 NOR40177088, §101 NOR12013998, §1 NOR40166613.

-/
open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact

namespace RDLNQ.AT

/-- A Landeswahlkreis: `seats` = mandates assigned to it under §4; `rwk` = its Regionalwahlkreise (§3(2)),
each the list of Parteisummen of parties 0,1,2,... (§96(4) Z 4 «die auf die einzelnen Parteien
entfallenden abgegebenen gültigen Stimmen (Parteisummen)»). -/
structure Land where
  seats : Nat
  rwk : List (List Nat)

/-- Parteisumme of party i in one Regionalwahlkreis (0 where it got no votes). -/
def vote (r : List Nat) (i : Nat) : Nat := r.getD i 0

/-- §96(7) «Die Gesamtsumme der im Landeswahlkreis für die Parteien abgegebenen gültigen Stimmen». -/
def Land.total (L : Land) : Nat := (L.rwk.map List.sum).sum

/-- A poll with n parties. §96(7): the total «wird ... durch die Anzahl der im Landeswahlkreis zu
vergebenden Mandate geteilt. Die so gewonnene und in jedem Fall auf die nächstfolgende ganze Zahl zu
erhöhende Zahl ist die Wahlzahl.» Both readings of «in jedem Fall ... erhöhen» (ceiling; quotient plus one)
give a Wahlzahl at least the exact quotient: the model takes any such `wz` (`wz_ge`).
`bwv i`: party i filed a Bundeswahlvorschlag (§106(1)); `sec i`: its mandates in the second procedure. -/
structure Poll where
  n : Nat
  lands : List Land
  wz : Land → Nat
  wz_ge : ∀ L ∈ lands, L.total ≤ wz L * L.seats
  bwv : Nat → Bool
  sec : Nat → Nat

/-- §97 «Jede Partei erhält so viele Mandate, wie die Wahlzahl in ihrer Parteisumme im
Regionalwahlkreis enthalten ist.» -/
def first (p : Poll) (i : Nat) : Nat :=
  (p.lands.map (fun L => (L.rwk.map (fun r => vote r i / p.wz L)).sum)).sum

/-- §107(2) «kein Mandat in einem Regionalwahlkreis»: the negation of this. -/
def regional (p : Poll) (i : Nat) : Prop := ∃ L ∈ p.lands, ∃ r ∈ L.rwk, 0 < vote r i / p.wz L

/-- Party i's valid votes in the whole Bundesgebiet, and all valid votes («abgegebenen gültigen Stimmen»). -/
def natl (p : Poll) (i : Nat) : Nat := (p.lands.map (fun L => (L.rwk.map (fun r => vote r i)).sum)).sum
def Poll.V (p : Poll) : Nat := (p.lands.map Land.total).sum

/-- §107(2) «Parteien, denen im ganzen Bundesgebiet kein Mandat in einem Regionalwahlkreis und weniger als
4% der abgegebenen gültigen Stimmen zugefallen sind, haben im dritten Ermittlungsverfahren auf die
Zuweisung von Mandaten keinen Anspruch.» §100(1) admits to the second procedure exactly the parties
with «ein Mandat» in a Regionalwahlkreis «oder ... mindestens 4%». -/
def considered (p : Poll) (i : Nat) : Prop := regional p i ∨ passes 4 100 p.V (natl p i)

/-- §101: second-procedure mandates go only to parties announced under §100. -/
def SecondOK (p : Poll) : Prop := ∀ i, 0 < p.sec i → considered p i

/-- §107(3) «alle 183 Mandate abzüglich der im ersten und im zweiten Ermittlungsverfahren jenen Parteien,
die keinen Bundeswahlvorschlag eingebracht haben, zugefallenen Mandate». §1(1) «Der Nationalrat besteht
aus 183 Mitgliedern». -/
def deduction (p : Poll) : Nat :=
  ((List.range p.n).map (fun i => if p.bwv i then 0 else first p i + p.sec i)).sum
def available (p : Poll) : Nat := 183 - deduction p

/-- §106(1) claim only with a Bundeswahlvorschlag and «gemäß § 107 Abs. 2 nicht ... ausgeschlossen». -/
def gate (p : Poll) (i : Nat) : Prop := p.bwv i = true ∧ considered p i

/-- §107(3)-(6): «Auf die übrigen Parteien werden ... mittels der Wahlzahl verteilt»; whatever the
d'Hondt table (4), Wahlzahl (5), lot (6) and repetitions (7)-(8), the result pairs parties with mandate
counts, uses up the available mandates, and gives mandates only to parties with a claim. -/
def Verteilung (p : Poll) (ps : List (Nat × Nat)) : Prop :=
  (∀ e ∈ ps, e.1 < p.n) ∧ Award (gate p) ps (available p)

theorem sum_zero {β : Type} (f : β → Nat) : ∀ l : List β, (∀ x ∈ l, f x = 0) → (l.map f).sum = 0
  | [], _ => rfl
  | a :: l, h => by
    simp only [List.map_cons, List.sum_cons]
    rw [h a (by simp), sum_zero f l (fun x hx => h x (by simp [hx]))]

theorem first_zero (p : Poll) (i : Nat) (h : ¬ regional p i) : first p i = 0 := by
  unfold first
  apply sum_zero
  intro L hL
  apply sum_zero
  intro r hr
  exact Nat.eq_zero_of_not_pos (fun hpos => h ⟨L, hL, r, hr, hpos⟩)

/-- General theorem, every poll: if no party keeps a claim, no distribution of the 183 mandates exists. -/
theorem no_distribution (p : Poll) (hsec : SecondOK p) (none : ∀ i < p.n, ¬ considered p i) :
    ¬ ∃ ps, Verteilung p ps := by
  rintro ⟨ps, hmem, haw⟩
  have hd : deduction p = 0 := by
    unfold deduction
    apply sum_zero
    intro i hi
    have hi' := List.mem_range.1 hi
    cases p.bwv i
    · simp only [Bool.false_eq_true, ite_false]
      rw [first_zero p i (fun h => none i hi' (Or.inl h)),
        Nat.eq_zero_of_not_pos (fun h => none i hi' (hsec i h))]
    · simp
  have hav : available p = 183 := by unfold available; rw [hd]
  refine no_award (gate p) ps (available p) (by rw [hav]; decide) ?_ haw
  intro e he hg
  exact none e.1 (hmem e he) hg.2

/-- Reachability of the 4 % part, sharp: n ≥ 1 parties sharing positive votes can all fall below 4 %
iff n ≥ 26. -/
theorem all_below_exact (n : Nat) :
    (∃ zs : List Nat, zs.length = n ∧ 0 < zs.sum ∧ ∀ z ∈ zs, ¬ passes 4 100 zs.sum z) ↔ 26 ≤ n := by
  rw [allFail_iff 4 100 n]
  omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ zs : List Nat, zs.length = n ∧ 0 < zs.sum ∧ ∀ z ∈ zs, ¬ passes 4 100 zs.sum z) ↔ 26 ≤ n := all_below_exact n

/-! The poll: 26 parties, each with m valid votes in every Regionalwahlkreis. -/

theorem getD_le (m : Nat) : ∀ (l : List Nat) (i : Nat), (∀ x ∈ l, x ≤ m) → l.getD i 0 ≤ m
  | [], _, _ => by simp
  | a :: _, 0, h => by simpa using h a (by simp)
  | a :: l, i + 1, h => by simpa using getD_le m l i (fun x hx => h x (by simp [hx]))

/-- A Landeswahlkreis with `sk.1` mandates and `sk.2` Regionalwahlkreise, m votes per party in each. -/
def eqLand (m : Nat) (sk : Nat × Nat) : Land := ⟨sk.1, List.replicate sk.2 (List.replicate 26 m)⟩

theorem total_eq (m : Nat) (sk : Nat × Nat) : (eqLand m sk).total = 26 * (sk.2 * m) := by
  simp only [eqLand, Land.total, List.map_replicate, sum_rep]
  exact Nat.mul_left_comm _ _ _

theorem land_natl (m i : Nat) (sk : Nat × Nat) :
    ((eqLand m sk).rwk.map (fun r => vote r i)).sum = sk.2 * vote (List.replicate 26 m) i := by
  simp only [eqLand, List.map_replicate, sum_rep]

theorem V_eq (m : Nat) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqLand m)).map Land.total).sum = 26 * ((ls.map Prod.snd).sum * m)
  | [] => by simp
  | sk :: ls => by
    simp only [List.map_cons, List.sum_cons]
    rw [total_eq, V_eq m ls, Nat.add_mul, Nat.mul_add]

theorem natl_le (m i : Nat) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqLand m)).map (fun L => (L.rwk.map (fun r => vote r i)).sum)).sum
      ≤ (ls.map Prod.snd).sum * m
  | [] => by simp
  | sk :: ls => by
    simp only [List.map_cons, List.sum_cons]
    rw [land_natl, Nat.add_mul]
    exact Nat.add_le_add
      (Nat.mul_le_mul_left _ (getD_le m _ i (fun x hx => Nat.le_of_eq (List.eq_of_mem_replicate hx))))
      (natl_le m i ls)

/-- In a Landeswahlkreis with fewer than 26 mandates per Regionalwahlkreis, m votes never reach the
Wahlzahl (which is at least 26·k·m / S). -/
theorem no_regional_any (m : Nat) (sk : Nat × Nat) (hS : sk.1 < 26 * sk.2) (w : Nat)
    (hw : (eqLand m sk).total ≤ w * (eqLand m sk).seats) (i : Nat) :
    ∀ r ∈ (eqLand m sk).rwk, vote r i / w = 0 := by
  intro r hr
  have hv : vote r i ≤ m :=
    getD_le m r i (fun x hx => by
      rw [List.eq_of_mem_replicate hr] at hx
      exact Nat.le_of_eq (List.eq_of_mem_replicate hx))
  rw [total_eq] at hw
  have hseat : (eqLand m sk).seats = sk.1 := rfl
  rw [hseat] at hw
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · rw [Nat.le_zero.1 hv, Nat.zero_div]
  apply Nat.div_eq_of_lt
  apply Nat.lt_of_le_of_lt hv
  apply Nat.lt_of_not_le
  intro hle
  have h1 : w * sk.1 ≤ m * sk.1 := Nat.mul_le_mul_right _ hle
  have h2 : m * sk.1 < m * (26 * sk.2) := Nat.mul_lt_mul_of_pos_left hS hm
  have h3 : m * (26 * sk.2) = 26 * (sk.2 * m) := by
    rw [Nat.mul_left_comm, Nat.mul_comm m]
  omega

theorem no_regional (m : Nat) (_hm : 0 < m) (sk : Nat × Nat) (hS : sk.1 < 26 * sk.2) (w : Nat)
    (hw : (eqLand m sk).total ≤ w * (eqLand m sk).seats) (i : Nat) :
    ∀ r ∈ (eqLand m sk).rwk, vote r i / w = 0 :=
  no_regional_any m sk hS w hw i

def eqPoll (m : Nat) (ls : List (Nat × Nat)) (wz : Land → Nat)
    (hwz : ∀ L ∈ ls.map (eqLand m), L.total ≤ wz L * L.seats) (bwv : Nat → Bool) (sec : Nat → Nat) : Poll :=
  ⟨26, ls.map (eqLand m), wz, hwz, bwv, sec⟩

theorem equal_none_any (m : Nat) (hm : 0 < m) (ls : List (Nat × Nat)) (hK : 0 < (ls.map Prod.snd).sum)
    (hls : ∀ sk ∈ ls, sk.1 < 26 * sk.2) (wz : Land → Nat) (hwz) (bwv sec) :
    ∀ i, ¬ considered (eqPoll m ls wz hwz bwv sec) i := by
  intro i h
  rcases h with ⟨L, hL, r, hr, hpos⟩ | hpass
  · obtain ⟨sk, hsk, rfl⟩ := List.mem_map.1 hL
    have := no_regional m hm sk (hls sk hsk) _ (hwz _ hL) i r hr
    change 0 < vote r i / wz (eqLand m sk) at hpos
    omega
  · unfold passes at hpass
    have hV : (eqPoll m ls wz hwz bwv sec).V = 26 * ((ls.map Prod.snd).sum * m) := V_eq m ls
    have hn : natl (eqPoll m ls wz hwz bwv sec) i ≤ (ls.map Prod.snd).sum * m := natl_le m i ls
    rw [hV] at hpass
    have ht : 0 < (ls.map Prod.snd).sum * m := Nat.mul_pos hK hm
    generalize (ls.map Prod.snd).sum * m = t at hpass hn ht
    omega

/-- The same for the 26 lists of the poll. -/
theorem equal_none (m : Nat) (hm : 0 < m) (ls : List (Nat × Nat)) (hK : 0 < (ls.map Prod.snd).sum)
    (hls : ∀ sk ∈ ls, sk.1 < 26 * sk.2) (wz : Land → Nat) (hwz) (bwv sec) :
    ∀ i < 26, ¬ considered (eqPoll m ls wz hwz bwv sec) i :=
  fun i _ => equal_none_any m hm ls hK hls wz hwz bwv sec i

/-- Main result: 26 parties with equal votes in every Regionalwahlkreis, in Landeswahlkreise with fewer
than 26 mandates per Regionalwahlkreis: whatever the Wahlzahl reading, Bundeswahlvorschläge and
second-procedure result allowed by §101, no distribution of the 183 mandates satisfies §107. -/
theorem cannot_distribute (m : Nat) (hm : 0 < m) (ls : List (Nat × Nat)) (hK : 0 < (ls.map Prod.snd).sum)
    (hls : ∀ sk ∈ ls, sk.1 < 26 * sk.2) (wz : Land → Nat) (hwz) (bwv sec)
    (hsec : SecondOK (eqPoll m ls wz hwz bwv sec)) :
    ¬ ∃ ps, Verteilung (eqPoll m ls wz hwz bwv sec) ps :=
  no_distribution _ hsec (equal_none m hm ls hK hls wz hwz bwv sec)

/-- Base case (before the conflict): one party with a Bundeswahlvorschlag and a claim ⇒ a distribution. -/
theorem base (p : Poll) (i : Nat) (hi : i < p.n) (h : gate p i) : ∃ ps, Verteilung p ps :=
  ⟨[(i, available p)], by intro e he; rw [List.mem_singleton.1 he]; exact hi,
   by simpa using award_of_pass (gate p) i [] (available p) h⟩

/-- §96(7) ceiling reading of the Wahlzahl satisfies `wz_ge` whenever the Landeswahlkreis has mandates. -/
def wzc (L : Land) : Nat := (L.total + L.seats - 1) / L.seats

theorem ceil_ge (a b : Nat) (hb : 0 < b) : a ≤ (a + b - 1) / b * b := by
  have h := Nat.div_add_mod (a + b - 1) b
  have h2 := Nat.mod_lt (a + b - 1) hb
  rw [Nat.mul_comm]
  generalize b * ((a + b - 1) / b) = x at h ⊢
  generalize (a + b - 1) % b = y at h h2
  omega

theorem wzc_ge : ∀ L : Land, 0 < L.seats → L.total ≤ wzc L * L.seats :=
  fun L h => ceil_ge L.total L.seats h

/-- §3(2): Regionalwahlkreise per Landeswahlkreis 1-9 (1A-1B, 2A-2D, 3A-3G, 4A-4E, 5A-5C, 6A-6D, 7A-7E,
8A-8B, 9A-9G). Any §4 distribution of the 183 mandates with fewer than 52 per Landeswahlkreis satisfies
`hls`; the example uses one such distribution (7,13,37,32,11,27,15,9,32), m = 1000 votes per party and
Regionalwahlkreis, every party with a Bundeswahlvorschlag and no second-procedure mandate. -/
def ks : List Nat := [2, 4, 7, 5, 3, 4, 5, 2, 7]
def ex : List (Nat × Nat) := [7, 13, 37, 32, 11, 27, 15, 9, 32].zip ks

example : (ex.map Prod.fst).sum = 183 := by decide
example : (ex.map Prod.snd).sum = 39 := by decide

theorem ex_hwz : ∀ L ∈ ex.map (eqLand 1000), L.total ≤ wzc L * L.seats := by
  intro L hL
  obtain ⟨sk, hsk, rfl⟩ := List.mem_map.1 hL
  apply wzc_ge
  show 0 < sk.1
  have hpos : ∀ x ∈ ex, 0 < x.1 := by decide
  exact hpos sk hsk

example : ¬ ∃ ps, Verteilung (eqPoll 1000 ex wzc ex_hwz (fun _ => true) (fun _ => 0)) ps :=
  cannot_distribute 1000 (by decide) ex (by decide) (by decide) wzc ex_hwz _ _
    (fun _ h => absurd h (Nat.lt_irrefl 0))

/-- Exact, every poll: the remaining mandates can be distributed iff none remain or some party has a claim. -/
theorem verteilung_iff (p : Poll) : (∃ ps, Verteilung p ps) ↔ available p = 0 ∨ ∃ i, i < p.n ∧ gate p i :=
  award_index_iff (gate p) p.n (available p)

end RDLNQ.AT
#print axioms RDLNQ.AT.no_distribution
#print axioms RDLNQ.AT.all_below_iff
#print axioms RDLNQ.AT.cannot_distribute
#print axioms RDLNQ.AT.base
#print axioms RDLNQ.AT.verteilung_iff
