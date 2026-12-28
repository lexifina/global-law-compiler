-- proof-id: pf-66ff1b7ece85
import WllLemmas.NoRecipient
namespace Town
-- 2010 L §1 'lakóhelyén'; §2 'nyilvántartásban szereplő lakóhelye'; §3 'szeptember 1-jei'
-- Stable ordinary town; all voters resident adult Hungarians, competent, no exclusions.
-- Ve §3 'jogerősen szereplő párt': k distinct such parties, registered before call.
-- §11 'közös egyéni jelöltet', §9/A 'nemzetiségi szervezet jelöltje': neither;
-- no minority roll entries so no §11/A list or §21/B 'legalább huszonöt százaléka'.
structure Poll where
  pop : Nat
  k : Nat
  names : Nat
  signs : Nat
  mayorSigns : Nat
  each : Nat
  outsider : Nat
  blank : Nat
  mayorA : Nat
  mayorB : Nat
  call : Nat
  org : Nat
  sheets : Nat
  direct : Nat
  filing : Nat
  afterFinal : Nat
-- Ve §§6,119 'hetvenedik és kilencvenedik', 'hatvankilencedik napot követően'
-- lawful nonholiday Sunday general poll; days before, filings before cut-off;
-- §§120,121 'jogerősen nyilvántartásba vett', 'ötvenedik napon'; §132 'negyedik napon'
-- §§307/G,I 'harmincnegyedik', 'harmincharmadik'; §307/N 'jogerőre emelkedését követő három napon belül'
def Timing (p : Poll) : Prop :=
  70 < p.call ∧ p.call < 90 ∧ p.org < 69 ∧ p.sheets + 8 ≤ p.org ∧ p.sheets ≤ 50 ∧
  p.direct < p.sheets ∧ 34 ≤ p.direct ∧ p.filing + 8 ≤ p.direct ∧ 33 ≤ p.filing ∧
  0 < p.afterFinal ∧ p.afterFinal ≤ 3
-- §5 '10 000-nél több' '25 000 lakosig 8 egyéni választókerületi és 3 kompenzációs listás'
-- Ve §§77,306/A 'mintegy hatszáz', 'megközelítően azonos': contiguous wards, two precincts each.
-- §§8,9 'csak egy jelöltet', 'legalább 1%-a', 'legalább 300'; Ve §§307/E,122 'hatvanhetedik',
-- 'egy jelöltet csak egy ajánlással': disjoint blocks per ward on stable rolls, extras in ward one.
-- Direct slate per ward = one per party + one independent. Two distinct independent mayors.
-- Ve §§120,124,129 'a jelölést elfogadja', 'külföldi támogatást ... nem használ fel': all
-- declarations, IDs, signatures proper and checked, sheets returned, no prohibited funding.
-- §10 'legalább kétharmadában'; Ve §307/J 'kivéve ... elutasította': every filing retained.
-- Ve §129 'legfeljebb háromszor'; §16 'törölni kell': all names distinct from every winner.
def FiledWards (p : Poll) := if 1200 ≤ 100*p.signs then 8 else 0
def Field (p : Poll) : Prop :=
  10000 < p.pop ∧ p.pop ≤ 25000 ∧ 8*1200 ≤ p.pop ∧ 0 < p.k ∧
  1200 ≤ 100*p.signs ∧ 300 ≤ p.mayorSigns ∧
  (p.k+1)*(1+p.signs) + 2*(1+p.mayorSigns) + p.k*p.names ≤ 1200 ∧
  2*8 ≤ 3*FiledWards p ∧ 3 ≤ p.names ∧ p.names ≤ 3*3
-- §§12,14 'egy jelöltre szavazhat', 'legtöbb érvényes'; Ve §§307/L,186,193
-- 'Külön szavazólap', 'két, egymást metsző vonallal', 'nem tartalmaz érvényes szavazatot'.
-- Per precinct partition 600 stamped ballots in consecutive single-cross blocks plus blanks.
-- §§307/M,N '0,5 százaléka', 'egyenlő számú': strict win outside recount margin.
def Clear (x y papers : Nat) := y < x ∧ papers ≤ 200*(x-y)
def Cast (p : Poll) : Prop :=
  0 < p.each ∧ p.k*p.each + p.outsider + p.blank = 600 ∧
  Clear (2*p.outsider) (2*p.each) 1200 ∧ 0 < p.mayorB ∧ p.mayorA+p.mayorB = 600 ∧
  Clear (16*p.mayorA) (16*p.mayorB) 9600
-- §20 'nem volt jelölt' excluded; §21 'nincs több jelölt' and §15(5) 'több mandátumot kap'
-- cannot trigger through three awards: three available per list, no departures or prior vacancies.
def Base (p : Poll) := Timing p ∧ Field p ∧ Cast p
def town : Poll := ⟨16000,21,3,12,300,20,180,0,400,200,80,68,50,45,36,2⟩
theorem reachable : Base town := by
  unfold Base Timing Field Cast Clear
  decide
-- §15(2) 'amellyel nem szereztek mandátumot'; (2a) 'ismételt szavazáson' not reached.
-- Uniform: every party loses every direct seat; independents contribute no fragments.
def fragments (p : Poll) := if p.each < p.outsider then 8*(2*p.each) else 0
def total (p : Poll) := p.k * fragments p
-- §15(4)b 'az a lista kap egy mandátumot ... míg kiosztásra kerül az összes mandátum'.
-- Relax quotient and draw order (§15(4)a,c): even arbitrary choices, repetitions allowed.
def Full (p : Poll) (a : List (Fin p.k)) : Prop := a.length = 3
-- §16(3)a 'Nem kap mandátumot ... öt százalékát nem érték el'; (5) 'nemzetiségi' absent.
def Floor (p : Poll) (a : List (Fin p.k)) : Prop := ∀ _i ∈ a, 5*total p ≤ 100*fragments p
/-- Only fragments for each party are used, no date, signature or name. -/
theorem conflict_any (p : Poll) (f : 0 < fragments p) (many : 20 < p.k) (a : List (Fin p.k))
    (full : Full p a) (gate : Floor p a) : False := by
  have low := Nat.mul_lt_mul_of_pos_right many f
  unfold Full at full
  apply WllLemmas.NoRecipient.impossible (fun _ => fragments p) (total p) 100 5 (fragments p)
    (fun _ => Nat.le_refl _) _ a (by omega) gate
  unfold total
  omega
theorem fragments_pos (p : Poll) (ok : Base p) : 0 < fragments p := by
  obtain ⟨pos,_,⟨win,_⟩,_⟩ := ok.2.2
  unfold fragments
  rw [if_pos (show p.each < p.outsider by omega)]
  omega
theorem conflict (p : Poll) (ok : Base p) (many : 20 < p.k) (a : List (Fin p.k))
    (full : Full p a) (gate : Floor p a) : False := conflict_any p (fragments_pos p ok) many a full gate
theorem noResult (a : List (Fin town.k)) : ¬ (Full town a ∧ Floor town a) :=
  fun h => conflict town reachable (by decide) a h.1 h.2
#print axioms reachable
#print axioms noResult
/-- Exact, every poll of this kind, lawful or not: the three seats can be given iff there is a party and either there
are at most 20 or none has fragments. -/
theorem full_any_iff (p : Poll) : (∃ a, Full p a ∧ Floor p a) ↔ 0 < p.k ∧ (p.k ≤ 20 ∨ fragments p = 0) := by
  constructor
  · rintro ⟨a, f, g⟩
    refine ⟨?_, ?_⟩
    · cases a with
      | nil => cases f
      | cons x _ => exact Nat.lt_of_le_of_lt (Nat.zero_le _) x.isLt
    · by_cases z : fragments p = 0
      · exact .inr z
      · exact .inl (Nat.le_of_not_lt fun many => conflict_any p (Nat.pos_of_ne_zero z) many a f g)
  · rintro ⟨k, h⟩
    refine ⟨List.replicate 3 ⟨0, k⟩, List.length_replicate, fun _ _ => ?_⟩
    unfold total
    rcases h with few | z
    · have := Nat.mul_le_mul_right (fragments p) few
      omega
    · simp [z]
/-- Exact, every lawful poll of this kind: the three list seats can be given iff there are at most 20 parties. The
planted fault is one party fewer than in `town`. -/
theorem full_iff (p : Poll) (ok : Base p) : (∃ a, Full p a ∧ Floor p a) ↔ p.k ≤ 20 := by
  have h1 := fragments_pos p ok; have h2 := ok.2.1.2.2.2.1
  rw [full_any_iff]; omega
#print axioms conflict
end Town
#print axioms Town.full_iff
