-- proof-id: pf-c04afd6b4879
import WllLemmas.VersionsExact
/-!
RDLN-O (19 Dec 2026), repair of rdlnn-1 (RDLN-N), narrowed as the proof check asked:
EN and CS ONLY, the texts' own rule (who has the right to compensation under Article 5(1)(c)) at the modelled
times; no claim about other language versions, about amounts actually paid, or about court outcomes.

Regulation (EC) No 261/2004, Article 5(1)(c): the right to compensation for a cancelled flight.
* EN: "(c) have the right to compensation by the operating air carrier in accordance with Article 7, unless:
  (i) they are informed of the cancellation at least two weeks before the scheduled time of departure; or
  (ii) they are informed ... between two weeks and seven days before ... and are offered re-routing, allowing them to
  depart no more than two hours before ... and to reach their final destination less than four hours after ...; or
  (iii) they are informed ... less than seven days before ... and are offered re-routing, allowing them to depart no
  more than one hour before ... and to reach their final destination less than two hours after ...".
* CS as published (OJ special edition in Czech, ch. 07, vol. 008, p. 10; the corrigendum quotes the same words
  after "místo:"): "mají ... právo na náhradu škody ..., jestliže i) nejsou o zrušení informováni alespoň dva týdny
  před plánovaným časem odletu, nebo ii) nejsou ... a není jim nabídnuto přesměrování ..., nebo iii) nejsou ...
  a není jim nabídnuto přesměrování ...".
* CS as corrected by the corrigendum OJ L 199, 28.7.2022, p. 31, point 5 (CELEX 32004R0261R(15)), "má být:":
  "..., ledaže: i) jsou o zrušení informováni alespoň dva týdny před ..., nebo ii) ... a je jim nabídnuto
  přesměrování, které jim umožní odletět nejdříve dvě hodiny před ... a dosáhnout ... méně než čtyři hodiny po ...,
  nebo iii) ... nejdříve jednu hodinu před ... méně než dvě hodiny po ...".
Article 5(3) (extraordinary circumstances) reads the same in EN and CS and is outside the model.
Core Lean 4 only; shared lemmas WllLemmas.Versions (streams/lib).
-/
namespace RDLNO.EU261Art5r

/-- One cancelled flight. All times in minutes. -/
structure Case where
  notice  : Nat   -- how long before the scheduled departure the passenger was informed of the cancellation
  offered : Bool  -- re-routing offered
  early   : Nat   -- how much earlier than scheduled the offered re-route departs (0 if not earlier)
  late    : Nat   -- how much later than scheduled the offered re-route reaches the final destination (0 if not later)
deriving DecidableEq, Repr

def wk : Nat := 14 * 24 * 60   -- two weeks
def sd : Nat := 7 * 24 * 60    -- seven days

/-- The EN exception, with the reading of "between two weeks and seven days" (clause (ii)) as a parameter. -/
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

/-- EN: the right to compensation holds unless the exception applies. Narrowest and widest faithful readings. -/
def enLo (c : Case) : Bool := !exWide c
def enHi (c : Case) : Bool := !exNarrow c

/-- CS as published, its own words, with every word left open that a reader might take differently:
    `win2` = "nejsou informováni ve lhůtě od dvou týdnů do sedmi dnů" (any reading),
    `r2`, `r3` = the re-routing time words ("nejpozději dvě hodiny před ... nejpozději čtyři hodiny po", any reading),
    `two` = "informováni alespoň dva týdny před" (constrained only by `TwoWeeks` below). Connective: "nebo" (or). -/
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

/-- The CS text as published grants the right in every case where the EN text grants it, under any reading of its
    open words, with clause (i) read as "not informed at least two weeks before" (two := notice ≥ wk). -/
theorem cs_never_narrower : ∀ win2 r2 r3 c, enHi c = true →
    csWords (fun c => decide (wk ≤ c.notice)) win2 r2 r3 c = true := by
  intro win2 r2 r3 c h
  have : decide (wk ≤ c.notice) = false := by
    cases hw : decide (wk ≤ c.notice)
    · rfl
    · simp [enHi, exNarrow, exWith, hw] at h
  simp [csWords, this]

/-! ## The witness, as one plain question about the texts
A passenger is told of the cancellation 3 days before the scheduled departure and offered a re-route that
leaves at the scheduled time and arrives 30 minutes late. Does the text of Article 5(1)(c) give the right to
compensation under Article 7? EN text: no (exception (iii)). CS text as published: yes (clause (i)). -/
def w : Case := ⟨3 * 24 * 60, true, 0, 30⟩

theorem answers : csLo w = true ∧ enHi w = false ∧ enLo w = false := by decide

/-- No reading is faithful to both the EN text and the CS text as published. -/
theorem no_common_reading :
    ¬ ∃ R, WllLemmas.Versions.Faithful enLo enHi R ∧ WllLemmas.Versions.Faithful csLo csHi R :=
  fun h => WllLemmas.Versions.no_common_two_of_witness csLo csHi enLo enHi w (by decide) (by decide)
    (match h with | ⟨R, a, b⟩ => ⟨R, b, a⟩)

/-- Over every case and every pair of faithful readings: wherever the EN exception applies even at its
    narrowest and the passenger was informed more than a day short of two weeks before, the CS text as
    published grants the right and the EN text does not. -/
theorem cs_grants_en_denies : ∀ R S : Case → Bool,
    WllLemmas.Versions.Faithful csLo csHi R → WllLemmas.Versions.Faithful enLo enHi S →
    ∀ c, c.notice + 1440 < wk → exNarrow c = true → R c = true ∧ S c = false := by
  intro R S hR hS c hn hx
  refine ⟨(hR c).1 (decide_eq_true hn), ?_⟩
  cases hs : S c
  · rfl
  · have := (hS c).2 hs
    simp [enHi, hx] at this

/-- The region is not a corner: every notice under seven days, with a re-route offered that departs no more than
    one hour early and arrives under two hours late (the clause (iii) offer). -/
theorem region_iii : ∀ n e l, n < sd → e ≤ 60 → l < 120 →
    csLo ⟨n, true, e, l⟩ = true ∧ enHi ⟨n, true, e, l⟩ = false := by
  intro n e l hn he hl
  simp only [csLo, enHi, exNarrow, exWith, sd, wk] at *
  constructor
  · exact decide_eq_true (by omega)
  · simp [hn, he, hl]

/-- Clause (ii) offers too: notice strictly between seven days and thirteen days, a re-route departing no more than
    two hours early and arriving under four hours late. -/
theorem region_ii : ∀ n e l, sd < n → n + 1440 < wk → e ≤ 120 → l < 240 →
    csLo ⟨n, true, e, l⟩ = true ∧ enHi ⟨n, true, e, l⟩ = false := by
  intro n e l hn hw he hl
  simp only [csLo, enHi, exNarrow, exWith, winNarrow, sd, wk] at *
  constructor
  · exact decide_eq_true (by omega)
  · have h1 : n < 20160 := by omega
    simp [hn, h1, he, hl]

/-! ## The 2022 corrigendum: corrected CS has the EN words ("ledaže", "jsou", "je jim nabídnuto",
"nejdříve", "méně než"), so its readings are EN's; the divergence ends with it. -/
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
end RDLNO.EU261Art5r

#print axioms RDLNO.EU261Art5r.cs_lo_sound
#print axioms RDLNO.EU261Art5r.cs_never_narrower
#print axioms RDLNO.EU261Art5r.answers
#print axioms RDLNO.EU261Art5r.no_common_reading
#print axioms RDLNO.EU261Art5r.cs_grants_en_denies
#print axioms RDLNO.EU261Art5r.region_iii
#print axioms RDLNO.EU261Art5r.region_ii
#print axioms RDLNO.EU261Art5r.en_lo_le_hi
#print axioms RDLNO.EU261Art5r.corrected_common
#print axioms RDLNO.EU261Art5r.corrected_answer
#print axioms RDLNO.EU261Art5r.published_vs_corrected
#print axioms RDLNO.EU261Art5r.forced_iff
#print axioms RDLNO.EU261Art5r.corrected_is_en
#print axioms RDLNO.EU261Art5r.frame_control
