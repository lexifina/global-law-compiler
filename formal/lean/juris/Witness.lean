import Juris
open Juris
namespace Audit
/- ID 2, ID 20 cells from anchors.jsonl. Interpret as closed integer rows only.
   Values for left/right endpoint bounds; labels are indices. -/
example := left_shift 91 136 [(91,135)] (by decide) (by simp [hit])
example := fit_time [501,550] [550,600] (by simp)
example := weekday_spec 2009 7 14 1 (by decide) -- ID 0; Tuesday
-- A single Boolean column: is coordinate at most 135? ID20's second lower bound
-- forces it false. The two rows together would force a contradiction.
def yes : State := fun _ => true
def c : Clauses := [[(0,true)]]
def both : Clauses := [[(0,true)],[(0,false)]]
example := rup_spec c.toArray yes (by simp [known,c,yes]) [(0,true)] [0] (by decide)
example := from_trace both [([],[0,1])] (by decide)
example := from_state c yes (by decide)
-- replay_spec proves that there is NO witness to p and t, not that there is one.
example : replay both.toArray [([],[0,1])] = true := by decide
example : known c.toArray yes := by simp [known,c,yes]
def rs : List Rule := [(0,.inl true)]
example := fixed_local rs yes (fun n => decide (n = 0)) (by simp [support,rs,yes]) (by simp [fixes,rs,right,yes])
example := representative rs yes (by simp [fixes,rs,right,yes])
-- ID20: independent lookups, and proposed joint lookup on one coordinate.
def row (i : Bool) (x : Bool → Int) := hit (if i then (91,135) else (136,180)) (x i)
example := part_pair (row true) (row false) id
  (by intro x y h; simp [row,h true rfl]) (by intro x y h; simp [row,h false rfl])
example := component_core row id (by intro i x y h; simp [row,h i rfl])
def a (x : Unit → Int) := x () ≤ 135
def b (x : Unit → Int) := 136 ≤ x ()
example := inconsistent_subset [a,b,fun x => 91 ≤ x ()] [a,b] (by simp)
  (by rintro ⟨x,h⟩; have := h a (by simp); have := h b (by simp); unfold a b at *; omega)
-- Path through variable 1 = coordinate, 0 = origin. ID 20
-- Lookups need both directions; projected graph here does NOT assert legal references.
def bounds (i j n : Int) := (i,j,n) ∈ ([(1,0,135),(0,1,-136)] : List Edge)
def es : List Edge := [(1,0,135),(0,1,-136)]
def one (i j n : Int) := (i,j,n) = (1,0,135)
def v : Times := fun i => if i = 1 then 135 else 0
example := path_sound (e:=one) (BoundPath.step (i:=1) (j:=0) (a:=135) rfl (.nil _)) v
  (by simp [one,v]; grind)
example := negative_cycle (e:=bounds)
  (BoundPath.step (i:=1) (j:=0) (a:=135) (by simp [bounds])
    (.step (j:=1) (a:= -136) (by simp [bounds]) (.nil _))) (by decide)
example := eliminate_all [0,1] es (by simp [es])
example := sum_negative [(1,0,135)] v (by simp [onTime,v]) 1 0 (-136) [0] (by decide)
example := time_no es 1 [0,1] (by decide)
example := time_yes [(1,0,135)] v (by decide)
example := path_yes [(1,0)] 1 0 [0] (by decide)
example := loop_yes [(1,0),(0,1)] 1 0 [1] (by decide) (by decide)
example := loop_no [(0,1)] id (by decide)
example := path_no [(0,1)] 1 0 (fun i => decide (i = 1)) (by decide)
example := chain (path_yes [(1,0),(0,1)] 1 0 [0] (by decide)) (path_yes [(1,0),(0,1)] 0 1 [1] (by decide))
example := extend (a:=0) (b:=1) (path_yes [(1,0)] 1 0 [0] (by decide))
-- closure from ID20 first upper bound
example := least_closed (V:=Int) (fun x i => i = 135 ∨ x i)
  (by intro x y h i t; exact t.imp_right (h i))
-- At ID2 endpoint 550, is upper stop included? test two readings, not a finding.
def eligible (q : Bool) := q = true
def shared (q : Bool) := 501 ≤ (550:Nat) ∧ (if q then 550 ≤ (550:Nat) else 550 < (550:Nat)) ∧ 550 ≤ (600:Nat)
example := robust_lead (ok:=eligible) (bad:=shared) ⟨⟨true,rfl⟩,by simp [eligible,shared]⟩
example := finite_readings [true,false] (fun _ => True) shared id (by decide) (by simp [shared])
example := missing_fact (fun _ => (550:Nat)) shared true false rfl (by simp [shared]) (by simp [shared])
example := tie_criterion [(550,true),(550,false)] (550,true) (by simp [top])
end Audit
