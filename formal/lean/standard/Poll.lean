import Vote
namespace Runoff
namespace Poll
inductive Name | A | B | C deriving BEq, DecidableEq, Repr
open Name
inductive Rank | abc | acb | bac | bca | cab | cba deriving DecidableEq, Repr
open Rank

def seq : Rank → List Name
| abc => [A,B,C]
| acb => [A,C,B]
| bac => [B,A,C]
| bca => [B,C,A]
| cab => [C,A,B]
| cba => [C,B,A]

def raised (s t : Rank) : Bool :=
  (seq s).erase A == (seq t).erase A && decide ((seq t).idxOf A ≤ (seq s).idxOf A)
def mark (drop : Option Name) (r : Rank) :=
  (seq r).find? fun k => some k != drop

def tally (l : List Rank) (drop : Option Name) (k : Name) :=
  (l.filter fun r => mark drop r == some k).length

def bins (l : List Rank) : Profile :=
  ⟨l.count abc,l.count acb,l.count bac,l.count bca,l.count cab,l.count cba⟩

theorem tallies (l : List Rank) :
    tally l none A = (bins l).a ∧ tally l none B = (bins l).b ∧
    tally l none C = (bins l).c ∧ tally l (some C) A = (bins l).againstB ∧
    tally l (some B) A = (bins l).againstC ∧ (bins l).n = l.length := by
  induction l with
  | nil => decide
  | cons x l ih =>
    simp only [tally,bins,Profile.againstB,Profile.againstC,Profile.n,
      Profile.a,Profile.b,Profile.c] at *
    cases x <;> simp only [List.filter_cons,List.count_cons,List.length_cons] <;>
      simp (config := {decide := true}) [mark,seq] at * <;> omega

-- First vote with no exclusion. First ties (including ties at the top),
-- direct majority, final tie or missing target are all outside the test.
inductive Outcome | order | direct | absent | draw | win | loss
  deriving BEq, DecidableEq, Repr
open Outcome

def finish (m n : Nat) :=
  if m > n - m then win else if m < n - m then loss else draw

def poll (l : List Rank) : Outcome :=
  let a := tally l none A
  let b := tally l none B
  let c := tally l none C
  if a == b || a == c || c == b then order
  else if max a (max b c) > l.length / 2 then direct
  else if min b c > a then absent
  else finish (tally l (some (if b < c then B else C)) A) l.length

theorem bridge (l : List Rank) :
    (poll l = win ↔ (bins l).strict ∧ (bins l).second ∧ (bins l).wins) ∧
    (poll l = loss ↔ (bins l).strict ∧ (bins l).second ∧ (bins l).loses) := by
  obtain ⟨ha,hb,hc,hu,hv,hn⟩ := tallies l
  simp only [poll,ha,hb,hc,← hn,Bool.or_eq_true,beq_iff_eq]
  simp only [Profile.strict,Profile.second,Profile.wins,Profile.loses,Profile.versusB,Profile.versusC]
  split
  · simp; omega
  split
  · simp; omega
  split
  · simp; omega
  split <;> simp only [hu,hv,finish] <;> split
  all_goals first | solve | simp; omega | split <;> simp <;> omega

#print axioms bridge
end Poll
end Runoff
