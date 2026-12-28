/-
  Deadlines.Check  (17 Dec 2026): the checker program.
  Event elimination with provenance (Fourier-Motzkin for difference constraints, the
  Floyd-Warshall / Bellman-Ford family): eliminate one event at a time; every derived arc
  remembers the chain of original constraints it sums; a negative self-loop is a clash
  (its chain is the cycle); otherwise days are chosen back to front.
-/
import Deadlines.Spec

namespace Deadlines

structure Arc where
  src : Nat
  dst : Nat
  w : Int
  why : List Nat
  deriving Repr

def arcsFrom (k : Nat) : List Con → List Arc
  | [] => []
  | c :: cs => ⟨c.src, c.dst, allowance c, [k]⟩ :: arcsFrom (k + 1) cs

def ins (v : Nat) (A : List Arc) : List Arc := A.filter (fun a => a.dst == v && a.src != v)
def outs (v : Nat) (A : List Arc) : List Arc := A.filter (fun b => b.src == v && b.dst != v)
def rest (v : Nat) (A : List Arc) : List Arc := A.filter (fun a => a.src != v && a.dst != v)

def joinArc (a b : Arc) : Arc := ⟨a.src, b.dst, a.w + b.w, a.why ++ b.why⟩

def elim (v : Nat) (A : List Arc) : List Arc :=
  rest v A ++ (ins v A).flatMap (fun a => (outs v A).map (fun b => joinArc a b))

/-- `a` is at least as tight as `b`: same events, no more days -/
def better (a b : Arc) : Bool := a.src == b.src && a.dst == b.dst && decide (a.w ≤ b.w)

/-- keep one tightest arc per pair of events (a dominated arc adds nothing) -/
def insertArc (a : Arc) : List Arc → List Arc
  | [] => [a]
  | b :: bs => if better b a then b :: bs else if better a b then insertArc a bs else b :: insertArc a bs

def prune (A : List Arc) : List Arc := A.foldr insertArc []

def lo1 : Int → List Int → Int
  | m, [] => m
  | m, x :: xs => lo1 (min m x) xs

def hi1 : Int → List Int → Int
  | m, [] => m
  | m, x :: xs => hi1 (max m x) xs

/-- the day chosen for `v`: the earliest upper bound, else the latest lower bound, else 0 -/
def valFor (v : Nat) (A : List Arc) (t : Nat → Int) : Int :=
  match (ins v A).map (fun a => t a.src + a.w) with
  | u :: us => lo1 u us
  | [] => match (outs v A).map (fun b => t b.dst - b.w) with
    | l :: ls => hi1 l ls
    | [] => 0

def badLoop (v : Nat) (a : Arc) : Bool := a.src == v && a.dst == v && decide (a.w < 0)

def run : List Nat → List Arc → Sum (List Nat) (Nat → Int)
  | [], _ => .inr (fun _ => 0)
  | v :: vs, A =>
    match A.find? (badLoop v) with
    | some a => .inl a.why
    | none =>
      match run vs (prune (elim v A)) with
      | .inl c => .inl c
      | .inr t =>
        -- memoized: the day of `v` is computed once, not at every lookup
        let val := valFor v A t
        .inr (fun x => if x = v then val else t x)

def nEvents : List Con → Nat
  | [] => 0
  | c :: cs => max (max c.src c.dst + 1) (nEvents cs)

def check (S : List Con) : Verdict :=
  match run (List.range (nEvents S)) (arcsFrom 0 S) with
  | .inl cyc => .clash cyc
  | .inr t => .schedule ((List.range (nEvents S)).map t)

/-! procedures -/
def consOf (p : Period) : List Con :=
  (match p.atLeast with | none => [] | some b => [⟨p.step, p.frm, -b.days, b.strict⟩]) ++
  (match p.atMost with | none => [] | some b => [⟨p.frm, p.step, b.days, b.strict⟩])

def flat : Nat → List Period → List (Con × Nat)
  | _, [] => []
  | k, p :: ps => (consOf p).map (fun c => (c, k)) ++ flat (k + 1) ps

def dedup : List Nat → List Nat
  | [] => []
  | x :: xs => if x ∈ dedup xs then dedup xs else x :: dedup xs

def owners (F : List (Con × Nat)) (cyc : List Nat) : List Nat :=
  dedup (cyc.map (fun i => ((F[i]?).map Prod.snd).getD 0))

def checkProc (P : List Period) : Verdict :=
  match check ((flat 0 P).map Prod.fst) with
  | .schedule s => .schedule s
  | .clash cyc => .clash (owners (flat 0 P) cyc)

end Deadlines
