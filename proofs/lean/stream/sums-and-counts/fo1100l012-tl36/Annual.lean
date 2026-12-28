-- proof-id: pf-2e4729a26475
import WllLemmas.FixedRows
namespace TL36
-- RG 36/2026 p:05jd04k2b "por categoria e grau profissional ... em cada grau"
-- DL1/18 art 4 "para o grau imediatamente superior"; art 18.2
-- "grupo único para cada grau": count openings by single destination, not people.
inductive Grade where | A | B | C | D | E | F deriving DecidableEq
open Grade
-- Point 1 "Fixar, para o ano de 2026 ... nas carreiras do regime geral"
-- Point 2 "no dia seguinte ao da sua publicação" (12 Aug, Série I 32).
-- Domain: 2026 general regime only. d is days since publication within that year.
abbrev Plan := Grade → Nat
def active (d : Nat) : Prop := 1 ≤ d ∧ d ≤ 19 + 30 + 31 + 30 + 31
-- "a) Técnico Superior do Grau A - 30 vagas; b) Técnico Superior do Grau B - 62 vagas;
-- c) Técnico Profissional do Grau C - 82 vagas; d) Técnico Profissional do Grau D – 74 vagas;
-- e) Técnico Administrativo do Grau E – 26 vagas; f) Assistente do Grau F - 3 vagas."
def rows : List (Grade × Nat) := [(A,30),(B,62),(C,82),(D,74),(E,26),(F,3)]
def split (f : Plan) := ∀ r ∈ rows, f r.1 = r.2
-- "o total de 276 vagas"; include even a possible unlisted reserve.
def mass (f : Plan) (reserve : Nat) := (rows.map (fun r => f r.1)).sum + reserve
def aggregate (f : Plan) (reserve : Nat) := mass f reserve = 276
-- Preamble p:05jd04j89 "599 ... grau B, 1.234 ao grau C, 1.636 ao grau D,
-- 1.477 ao grau E, 525 ao grau F e 51 à categoria de Assistente, grau G."
-- Service counts indexed by NEXT grade. Not a conclusion on admission.
def service : Plan | A => 599 | B => 1234 | C => 1636 | D => 1477 | E => 525 | F => 51
-- "cinco por cento": nearest as diagnostic only. Art 7.1 "até um limite de dez
-- por cento": numerical check on service bases only, not inferred eligibility.
def nearest (n : Nat) := (5*n+50)/100
def localPlan : Plan := nearest ∘ service
theorem baseline : active 1 ∧ split localPlan ∧ mass service 0 = 5522 ∧
    nearest (mass service 0) = 276 ∧ mass localPlan 0 = 277 ∧
    ∀ g, 10 * localPlan g ≤ service g := by
  refine ⟨by unfold active; omega, ?_, rfl, rfl, rfl, ?_⟩
  · intro r hr
    simp [rows] at hr
    rcases hr with h|h|h|h|h|h <;> subst r <;> rfl
  · intro g; cases g <;> decide
-- Pooled alternative takes the residual from f, preserving the first five rows.
def balanced (g : Grade) := if g = F then localPlan g - 1 else localPlan g
theorem repair : aggregate balanced 0 ∧ ¬ split balanced := by
  refine ⟨rfl, fun h => ?_⟩
  have bad : balanced F = 3 := h (F,3) (by simp [rows])
  exact (by decide : balanced F ≠ 3) bad
-- Obligations on the original fixing, not a duty to run or fill a contest.
def complies (d : Nat) (f : Plan) (reserve : Nat) :=
  active d → split f ∧ aggregate f reserve
theorem impossible (d : Nat) (hd : active d) (f : Plan) (reserve : Nat) :
    ¬ complies d f reserve := by
  intro h
  have pair := h hd
  have cap : mass f reserve ≤ 276 := Nat.le_of_eq pair.2
  have lim := (WllLemmas.FixedRows.bound rows f pair.1 reserve 276).mp cap
  have count : (rows.map Prod.snd).sum = 277 := rfl
  omega
/-- Exact: the decree can be complied with on a day iff it is not in force on that day. -/
theorem complies_iff (d : Nat) (f : Plan) (reserve : Nat) : complies d f reserve ↔ ¬ active d :=
  ⟨fun h hd => impossible d hd f reserve h, fun h hd => absurd hd h⟩
theorem original : ¬ ∃ f r, complies 1 f r := by
  rintro ⟨f,r,h⟩
  exact impossible 1 baseline.1 f r h
/-- Exact, with any unlisted reserve: the printed rows fit a total iff it is 277 or more. 276, the printed total, is the
planted fault and 277 the control. -/
theorem total_iff (total : Nat) : (∃ f reserve, split f ∧ mass f reserve = total) ↔ 277 ≤ total :=
  WllLemmas.FixedRows.total_with_reserve_iff rows (by decide) total
#print axioms total_iff
#print axioms baseline
#print axioms repair
#print axioms impossible
#print axioms original
end TL36
