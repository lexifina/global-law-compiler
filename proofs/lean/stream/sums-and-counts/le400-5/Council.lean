-- proof-id: pf-11135ffa464d
import Std
-- Ordinary municipal contest; two approved groups, all eligible, no withdrawals.
-- K §5-5: “Medlemstallet skal være et oddetall” and “minst 27 medlemmer i kommuner
-- med over 10 000, men ikke over 50 000 innbyggere.” Unchanged at relevant census.
def band (pop n : Nat) := 10000 < pop ∧ pop ≤ 50000 ∧ 27 ≤ n ∧ n % 2 = 1
-- V §5-2 “minst syv kandidater” / “maksimalt inneholde seks flere navn”
def sizeOK (n k : Nat) := 7 ≤ k ∧ k ≤ n + 6
-- §5-1 “Kandidater kan bare stå på ett listeforslag i valgdistriktet.”
-- §5-2 “Navnene til kandidatene skal settes opp i rekkefølge.”
def A := [1,2,3,4,5,6,7]
def B := [8,9,10,11,12,13,14]
-- §14-1 “hvis ingen eller bare ett listeforslag er godkjent.”
def majority (approved : Nat) := approved ≤ 1
-- §5-4 “én prosent” / “minst like mange personer som det skal velges medlemmer”
-- Two disjoint blocks of 100 additional electors; 10000 at previous election.
-- §5-4 “Underskriverne må ha stemmerett i valgdistriktet og kan bare skrive under på ett listeforslag.”
theorem inputs : band 12000 27 ∧ sizeOK 27 A.length ∧ sizeOK 27 B.length ∧
    (A ++ B).Nodup ∧ 100 * 100 ≥ 10000 ∧ 100 ≥ 27 ∧ ¬ majority [A,B].length := by
  unfold band sizeOK majority A B; decide
abbrev Counts := Nat × Nat
-- §11-4 “1,4-3-5-7 osv.” denominators scaled by 5; next largest wins.
def divisor (won : Nat) := if won = 0 then 7 else 5 * (2*won+1)
-- §13-1 “like mange listestemmer som det skal velges medlemmer” (no slengers).
-- §11-4 “samme kvotient ... flest stemmer”; A wins ties by more votes.
def tally : Nat → Counts
 | 0 => (0,0)
 | n+1 =>
   let (a,b) := tally n
   if (101*27)*divisor b ≥ (100*27)*divisor a then (a+1,b) else (a,b+1)
theorem initial : tally 27 = (14,13) := by decide
-- §13-2(4) “skal det overskytende antallet mandater fordeles mellom de
-- øvrige listene etter § 13-1.” Only one other list per donor. Allow even
-- simultaneous transfers or partial steps. false deletes the duty to pass on
-- every excess mandate; the unused part may then lapse.
def Step (mandatory : Bool) (p q : Counts) : Prop :=
  ∃ x y u v : Nat, x ≤ p.1 - A.length ∧ y ≤ p.2 - B.length ∧
    u ≤ x ∧ v ≤ y ∧ (mandatory = true → u = x ∧ v = y) ∧
    q.1 + x = p.1 + v ∧ q.2 + y = p.2 + u
inductive Reach (m : Bool) : Counts → Prop where
 | first : Reach m (tally 27)
 | next {p q} : Reach m p → Step m p q → Reach m q
-- §13-2(1–2) “skal valgstyret kåre de valgte representantene” and
-- “Hvis flere kandidater har fått like mange personstemmer, er rekkefølgen
-- på listen avgjørende.” All zero, no bonus. Only require regular positions:
-- (3) “Så langt det er mulig” modifies “vararepresentanter”.
def filled (p : Counts) :=
  (A.take p.1).length = p.1 ∧ (B.take p.2).length = p.2
-- Switch for §13-2(4) “skal det overskytende antallet mandater fordeles”.
def mustTransfer : Bool := true
theorem conservation {p} (h : Reach mustTransfer p) : p.1 + p.2 = 27 := by
  induction h with
  | first => rw [initial]; decide
  | next _ s ih =>
    obtain ⟨x,y,u,v,_,_,_,_,pass,ha,hb⟩ := s
    simp [mustTransfer] at pass
    omega
-- Countermodel when surplus can lapse: strike seven and six; transfer none.
theorem relaxed : ∃ p, Reach false p ∧ filled p := by
  refine ⟨(7,7), Reach.next Reach.first ?_, ?_⟩
  · rw [initial]; exact ⟨7,6,0,0,by decide⟩
  · unfold filled A B; decide
theorem noReturn : ¬ ∃ p, Reach mustTransfer p ∧ filled p := by
  rintro ⟨p,h,ha,hb⟩
  simp [A,B] at ha hb
  have total := conservation h
  omega
#print axioms inputs
#print axioms initial
#print axioms conservation
#print axioms relaxed
#print axioms noReturn

/-- Exact: 27 seats can be filled from lists of a and b names, with nothing left over, iff a + b ≥ 27. The lists above
have fourteen names together. -/
theorem names_iff (a b : Nat) : (∃ p : Counts, p.1 + p.2 = 27 ∧ p.1 ≤ a ∧ p.2 ≤ b) ↔ 27 ≤ a + b := by
  constructor
  · rintro ⟨p, h⟩; omega
  · intro h; exact ⟨(min a 27, 27 - min a 27), by simp only; omega⟩
#print axioms names_iff
