-- proof-id: pf-21252c54c2f7
import WllLemmas.VersionsExact
/-!
RDLN-N (19 Dec 2026). Regulation (EC) No 261/2004, Article 5(1)(c): compensation for a cancelled flight.
Versions compared over one shared model:
* EN (and every version with the "unless (i) ... or (ii) ... or (iii) ..." frame);
* CS as published (OJ special edition in Czech, ch. 07, vol. 008, p. 10; text quoted in the corrigendum):
  "mají ... právo na náhradu škody ..., jestliže i) nejsou o zrušení informováni alespoň dva týdny před
  plánovaným časem odletu, nebo ii) nejsou ... a není jim nabídnuto přesměrování ..., nebo iii) nejsou ...
  a není jim nabídnuto přesměrování ...";
* CS as corrected by the corrigendum OJ L 199, 28.7.2022, p. 31, point 5 (CELEX 32004R0261R(15)):
  "..., ledaže: i) jsou o zrušení informováni alespoň dva týdny před ..., nebo ii) ... a je jim nabídnuto
  přesměrování, které jim umožní odletět nejdříve dvě hodiny před ... a dosáhnout ... méně než čtyři hodiny po ...,
  nebo iii) ... nejdříve jednu hodinu před ... méně než dvě hodiny po ...".
Article 5(3) (extraordinary circumstances) is the same in every version and is outside the model.
Core Lean 4 only; shared lemmas WllLemmas.Versions.
-/
namespace RDLNN.EU261Art5

/-- One cancelled flight. All times in minutes. -/
structure Case where
  notice  : Nat   -- how long before the scheduled departure the passenger was informed of the cancellation
  offered : Bool  -- re-routing offered
  early   : Nat   -- how much earlier than scheduled the offered re-route departs (0 if not earlier)
  late    : Nat   -- how much later than scheduled the offered re-route reaches the final destination (0 if not later)
deriving DecidableEq, Repr

def wk : Nat := 14 * 24 * 60   -- two weeks
def sd : Nat := 7 * 24 * 60    -- seven days

/-- The EN exception, with the reading of "between two weeks and seven days" (clause (ii)) as a parameter:
    "unless (i) at least two weeks; or (ii) between two weeks and seven days and offered re-routing departing
    no more than two hours before and arriving less than four hours after; or (iii) less than seven days and
    offered re-routing departing no more than one hour before and arriving less than two hours after". -/
def exWith (win : Nat → Bool) (c : Case) : Bool :=
  decide (wk ≤ c.notice) ||
  (win c.notice && (c.offered && (decide (c.early ≤ 120) && decide (c.late < 240)))) ||
  (decide (c.notice < sd) && c.offered && decide (c.early ≤ 60) && decide (c.late < 120))

def winWide (n : Nat) : Bool := decide (sd ≤ n) && decide (n ≤ wk)    -- both ends included
def winNarrow (n : Nat) : Bool := decide (sd < n) && decide (n < wk)  -- both ends excluded

/-- EN exception at its WIDEST and at its NARROWEST. -/
def exWide (c : Case) : Bool := exWith winWide c
def exNarrow (c : Case) : Bool := exWith winNarrow c

theorem bool_mono : ∀ a b A X Y : Bool, (a = true → b = true) →
    (A || (a && X) || Y) = true → (A || (b && X) || Y) = true := by decide

theorem win_mono : ∀ n, winNarrow n = true → winWide n = true := by
  intro n h
  simp only [winNarrow, winWide, Bool.and_eq_true, decide_eq_true_eq] at *
  omega

theorem narrow_le_wide : ∀ c, exNarrow c = true → exWide c = true :=
  fun c h => bool_mono _ _ _ _ _ (win_mono c.notice) h

/-- EN: compensation is due unless the exception applies. Narrowest and widest faithful readings. -/
def enLo (c : Case) : Bool := !exWide c
def enHi (c : Case) : Bool := !exNarrow c

/-- CS as published, its own words, with every word left open that a reader might take differently:
    `win2` = "nejsou informováni ve lhůtě od dvou týdnů do sedmi dnů" (any reading),
    `r2`, `r3` = the re-routing time words ("nejpozději dvě hodiny před ... nejpozději čtyři hodiny po", any reading),
    `two` = "informováni alespoň dva týdny před" (any reading that counts a passenger informed at least
    two weeks less one day before as informed at least two weeks before is excluded below). -/
def csWords (two win2 : Case → Bool) (r2 r3 : Case → Bool) (c : Case) : Bool :=
  !(two c) || (!(win2 c) && !(c.offered && r2 c)) || (!(decide (c.notice < sd)) && !(c.offered && r3 c))

/-- "informed at least two weeks before" read in any way that does NOT count a passenger informed more
    than a full day short of two weeks as informed at least two weeks before (calendar or clock reckoning). -/
def TwoWeeks (two : Case → Bool) : Prop := ∀ c, c.notice + 1440 < wk → two c = false

/-- CS (published) narrowest reading used here: clause (i) alone, for a passenger informed more than a day
    short of two weeks before. Every faithful CS reading contains it (`cs_lo_sound`). -/
def csLo (c : Case) : Bool := decide (c.notice + 1440 < wk)
/-- CS (published) widest reading: no bound needed. -/
def csHi (_ : Case) : Bool := true

theorem cs_lo_sound : ∀ two win2 r2 r3, TwoWeeks two → ∀ c, csLo c = true → csWords two win2 r2 r3 c = true := by
  intro two win2 r2 r3 h c hc
  have h1 : two c = false := h c (of_decide_eq_true hc)
  simp [csWords, h1]

/-- CS (published) grants compensation in every case where EN grants it, under any reading of its open words
    with clause (i) read as "not informed at least two weeks before" (two := notice ≥ wk). -/
theorem cs_never_less : ∀ win2 r2 r3 c, enHi c = true →
    csWords (fun c => decide (wk ≤ c.notice)) win2 r2 r3 c = true := by
  intro win2 r2 r3 c h
  have : decide (wk ≤ c.notice) = false := by
    cases hw : decide (wk ≤ c.notice)
    · rfl
    · simp [enHi, exNarrow, exWith, hw] at h
  simp [csWords, this]

/-! ## The witness, as one plain question
A passenger is told of the cancellation 3 days before the scheduled departure and offered a re-route that
leaves at the scheduled time and arrives 30 minutes late. Is compensation under Article 7 due? -/
def w : Case := ⟨3 * 24 * 60, true, 0, 30⟩

theorem answers : csLo w = true ∧ enHi w = false ∧ enLo w = false := by decide

/-- No reading is faithful to both EN and CS as published. -/
theorem no_common_reading :
    ¬ ∃ R, WllLemmas.Versions.Faithful enLo enHi R ∧ WllLemmas.Versions.Faithful csLo csHi R :=
  fun h => WllLemmas.Versions.no_common_two_of_witness csLo csHi enLo enHi w (by decide) (by decide)
    (match h with | ⟨R, a, b⟩ => ⟨R, b, a⟩)

/-- Over every case and every pair of faithful readings: wherever the EN exception applies even at its
    narrowest and the passenger was informed more than a day short of two weeks before, CS pays and EN does not. -/
theorem cs_pays_en_refuses : ∀ R S : Case → Bool,
    WllLemmas.Versions.Faithful csLo csHi R → WllLemmas.Versions.Faithful enLo enHi S →
    ∀ c, c.notice + 1440 < wk → exNarrow c = true → R c = true ∧ S c = false := by
  intro R S hR hS c hn hx
  refine ⟨(hR c).1 (decide_eq_true hn), ?_⟩
  cases hs : S c
  · rfl
  · have := (hS c).2 hs
    simp [enHi, hx] at this

/-- The region is not a corner: every notice from 1 day to 12 days, any on-time re-route arriving under
    two hours late (the clause (iii) offer), and also clause (ii) offers. -/
theorem region_iii : ∀ n e l, n < sd → e ≤ 60 → l < 120 →
    csLo ⟨n, true, e, l⟩ = true ∧ enHi ⟨n, true, e, l⟩ = false := by
  intro n e l hn he hl
  simp only [csLo, enHi, exNarrow, exWith, sd, wk] at *
  constructor
  · exact decide_eq_true (by omega)
  · simp [hn, he, hl]

/-! ## Consequence: the least amount payable (Article 7(1)(a) EUR 250, Article 7(2)(a) reduction by 50 %
for a re-route arriving no more than two hours late; flights of 1500 km or less). -/
def leastPay (comp : Bool) (late : Nat) : Nat := if comp then (if late ≤ 120 then 125 else 250) else 0

theorem money : ∀ R S : Case → Bool,
    WllLemmas.Versions.Faithful csLo csHi R → WllLemmas.Versions.Faithful enLo enHi S →
    leastPay (R w) w.late = 125 ∧ leastPay (S w) w.late = 0 := by
  intro R S hR hS
  obtain ⟨h1, h2⟩ := cs_pays_en_refuses R S hR hS w (by decide) (by decide)
  rw [h1, h2]
  exact ⟨rfl, rfl⟩

/-! ## The 2022 corrigendum: corrected CS has the EN words ("ledaže", "jsou", "je jim nabídnuto",
"nejdříve", "méně než"), so its readings are EN's; the divergence is gone. -/
def csCorrLo (c : Case) : Bool := enLo c
def csCorrHi (c : Case) : Bool := enHi c

theorem en_lo_le_hi : ∀ c, enLo c = true → enHi c = true := by
  intro c h
  unfold enHi
  cases hn : exNarrow c
  · rfl
  · have hw : exWide c = true := narrow_le_wide c hn
    simp [enLo, hw] at h

theorem corrected_common :
    ∃ R, WllLemmas.Versions.Faithful enLo enHi R ∧ WllLemmas.Versions.Faithful csCorrLo csCorrHi R :=
  ⟨enLo, fun c => ⟨id, en_lo_le_hi c⟩, fun c => ⟨id, en_lo_le_hi c⟩⟩

theorem corrected_answer : csCorrHi w = false := by decide

theorem published_vs_corrected :
    ¬ ∃ R, WllLemmas.Versions.Faithful csCorrLo csCorrHi R ∧ WllLemmas.Versions.Faithful csLo csHi R :=
  fun h => WllLemmas.Versions.no_common_two_of_witness csLo csHi csCorrLo csCorrHi w (by decide) (by decide)
    (match h with | ⟨R, a, b⟩ => ⟨R, b, a⟩)

/-- Exact, every case and every pair of faithful readings: the English text and the Czech text as published always
answer differently exactly where the passenger was told more than a day short of two weeks before and the English
exception applies even at its narrowest. (`corrected_common` holds because the corrected Czech words are taken to have
the English readings; its content is that reading of the corrigendum, not a theorem about it.) -/
theorem forced_iff (c : Case) :
    (∀ R S, WllLemmas.Versions.Faithful csLo csHi R → WllLemmas.Versions.Faithful enLo enHi S → R c ≠ S c) ↔
      c.notice + 1440 < wk ∧ exNarrow c = true := by
  refine (WllLemmas.Versions.forced_apart_iff csLo csHi enLo enHi (fun _ _ => rfl) en_lo_le_hi c).trans ?_
  simp [csLo, csHi, enHi]

/-! The corrected Czech in its own words, over the same open words as `csWords`: "ledaže" for "jestliže", and the three
negations gone. -/
def csCorrWords (two win2 : Case → Bool) (r2 r3 : Case → Bool) (c : Case) : Bool :=
  !(two c || (win2 c && (c.offered && r2 c)) || (decide (c.notice < sd) && c.offered && r3 c))
/-- Read with the times it states ("nejdříve dvě hodiny před", "méně než čtyři hodiny po", "nejdříve jednu hodinu před",
"méně než dvě hodiny po") and both ends of the notice window in or out, the corrected text is the English one. -/
theorem corrected_is_en (win : Nat → Bool) (c : Case) :
    csCorrWords (fun c => decide (wk ≤ c.notice)) (fun c => win c.notice)
      (fun c => decide (c.early ≤ 120) && decide (c.late < 240))
      (fun c => decide (c.early ≤ 60) && decide (c.late < 120)) c = !exWith win c := by
  simp only [csCorrWords, exWith, Bool.and_assoc]
/-- Control, every reading of the open words that counts the witness's re-route as meeting clause (iii): the published
frame grants the compensation and the corrected frame refuses it. The conjunction and the negations decide, not the times. -/
theorem frame_control (two win2 r2 r3 : Case → Bool) (h2 : TwoWeeks two) (h3 : r3 w = true) :
    csWords two win2 r2 r3 w = true ∧ csCorrWords two win2 r2 r3 w = false := by
  refine ⟨cs_lo_sound two win2 r2 r3 h2 w (by decide), ?_⟩
  have a : decide (w.notice < sd) = true := by decide
  have b : w.offered = true := rfl
  simp [csCorrWords, a, b, h3]
end RDLNN.EU261Art5

#print axioms RDLNN.EU261Art5.cs_lo_sound
#print axioms RDLNN.EU261Art5.cs_never_less
#print axioms RDLNN.EU261Art5.answers
#print axioms RDLNN.EU261Art5.no_common_reading
#print axioms RDLNN.EU261Art5.cs_pays_en_refuses
#print axioms RDLNN.EU261Art5.region_iii
#print axioms RDLNN.EU261Art5.money
#print axioms RDLNN.EU261Art5.en_lo_le_hi
#print axioms RDLNN.EU261Art5.corrected_common
#print axioms RDLNN.EU261Art5.corrected_answer
#print axioms RDLNN.EU261Art5.published_vs_corrected
#print axioms RDLNN.EU261Art5.forced_iff
#print axioms RDLNN.EU261Art5.corrected_is_en
#print axioms RDLNN.EU261Art5.frame_control
