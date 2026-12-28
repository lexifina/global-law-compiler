-- proof-id: pf-f501e13488e4
import ladder.Cut
/- Boolean check of a whole table. Selector semantics is first matching
   prefix, including a last row ending at an external exclusive limit. -/
namespace Schedule

def select (a : Row) (rest : List Row) (x : Nat) : Row :=
  match rest with
  | [] => a
  | b::t => if x < b.start then a else select b t x

def Valid (a : Row) (rest : List Row) (endAt : Nat) : Prop :=
  match rest with
  | [] => a.start < endAt
  | b::t => a.start < b.start ∧ Valid b t endAt

theorem inside {a : Row} {rs : List Row} {n : Nat} (h : Valid a rs n) : a.start < n := by
  induction rs generalizing a with
  | nil => exact h
  | cons b t ih =>
    simp only [Valid] at h
    exact Nat.lt_trans h.1 (ih h.2)

theorem initial {a : Row} {rs : List Row} {n : Nat} (h : Valid a rs n) :
    select a rs a.start = a := by
  cases rs with
  | nil => rfl
  | cons b t =>
    simp only [Valid] at h
    simp [select,h.1]

def checkSeams (a : Row) (rest : List Row) (n y : Nat) : Bool :=
  match rest with
  | [] => decide (a.start < n)
  | b::t => decide (a.start < b.start) &&
      decide (bill a.links (b.start-1-a.start) y (b.start-1) ≤ bill b.links 0 y b.start) &&
      checkSeams b t n y

def Safe (a : Row) (rest : List Row) (n y : Nat) :=
   ∀ x, a.start ≤ x → x+1 < n → fee (select a rest) x y ≤ fee (select a rest) (x+1) y

theorem seam_spec (a : Row) (rs : List Row) (n y : Nat) :
    checkSeams a rs n y = true ↔ Valid a rs n ∧ Safe a rs n y := by
  induction rs generalizing a with
  | nil =>
    rw [checkSeams,Valid,decide_eq_true_eq]
    exact ⟨fun ok => ⟨ok,fun x _ _ => inRow _ (Nat.le_succ _) rfl⟩, And.left⟩
  | cons b t ih =>
    rw [checkSeams,Valid,Bool.and_eq_true,Bool.and_eq_true,decide_eq_true_eq,
        decide_eq_true_eq,ih]
    constructor
    · rintro ⟨⟨start,step⟩,v,tail⟩
      refine ⟨⟨start,v⟩,?_⟩
      intro x hx hn
      by_cases xb : x < b.start
      · by_cases sx : x+1 < b.start
        · apply inRow _ (Nat.le_succ _);simp [select,xb,sx]
        · have e : b.start = x+1 := by omega
          have q : select b t (x+1) = b := e ▸ initial v
          rw [e,Nat.add_sub_cancel] at step
          simpa [fee,select,xb,sx,q,e] using step
      · have sx : ¬x+1 < b.start := by omega
        simpa only [fee,select,ite_eq_right xb,ite_eq_right sx] using tail x (by omega) hn
    · rintro ⟨⟨start,v⟩,safe⟩
      refine ⟨⟨start,?_⟩,v,?_⟩
      · have h := inside v
        have old := safe (b.start-1) (by omega) (by omega)
        rw [Nat.sub_add_cancel (by omega : 1 ≤ b.start)] at old
        simpa [fee,select,show b.start-1 < b.start by omega,initial v] using old
      · intro x hx hn
        have xb : ¬x < b.start := by omega
        have sx : ¬x+1 < b.start := by omega
        simpa only [fee,select,ite_eq_right xb,ite_eq_right sx] using safe x (by omega) hn

end Schedule
#print axioms Schedule.seam_spec

namespace Schedule

def checkBox (a : Row) (rs : List Row) (n m : Nat) : Bool :=
  decide (a.start = 0) && (List.range (m+1)).all (checkSeams a rs n)

theorem box_spec (a : Row) (rs : List Row) (n m : Nat) :
    checkBox a rs n m = true ↔ a.start = 0 ∧ Valid a rs n ∧
    ∀ x y, x+1 < n → y ≤ m → fee (select a rs) x y ≤ fee (select a rs) (x+1) y := by
  simp only [checkBox,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,
    List.mem_range,seam_spec]
  constructor
  · rintro ⟨start,h⟩
    exact ⟨start,(h 0 (by omega)).1,fun x y hn hy => (h y (by omega)).2 x (by omega) hn⟩
  · rintro ⟨start,v,safe⟩
    exact ⟨start,fun y h => ⟨v,fun x _ hn => safe x y hn (by omega)⟩⟩

def within (a : Row) (y x : Nat) : Nat := bill a.links (x-a.start) y x

def cutOk (a : Row) (hi t y q : Nat) : Bool :=
  decide (a.start ≤ q) && decide (q ≤ hi+1) &&
  (decide (q = a.start) || decide (within a y (q-1) < t)) &&
  (decide (q = hi+1) || decide (t < within a y q))

theorem cutOk_spec (a : Row) (hi t y q : Nat) :
    cutOk a hi t y q = true ↔ gap (within a y) a.start hi t q := by
  simp [cutOk,gap,and_assoc]

def validCuts (a : Row) (hi t : Nat) (xs : List Nat) (startY : Nat) : Bool :=
  match xs with
  | [] => true
  | q::rest => cutOk a hi t startY q && validCuts a hi t rest (startY+1)

def AbsentIn (a : Row) (hi t m startY : Nat) :=
    ∀ y x, startY ≤ y → y < startY+m → a.start ≤ x → x ≤ hi → within a y x ≠ t

theorem range_sound {a : Row} {hi t : Nat} (xs : List Nat) (i : Nat)
    (cert : validCuts a hi t xs i = true) : AbsentIn a hi t xs.length i := by
  induction xs generalizing i with
  | nil => intro y x; simp; omega
  | cons q qs ih =>
    simp only [validCuts,Bool.and_eq_true,cutOk_spec] at cert
    intro y x l h xl xh
    simp only [List.length_cons] at h
    by_cases e : y = i
    · subst y
      exact absent (fun u v _ uv _ => rising _ _ (Nat.sub_le_sub_right uv _) uv) cert.1 x xl xh
    · exact ih (i+1) cert.2 y x (by omega) (by omega) xl xh

theorem range_complete {a : Row} {hi t : Nat} (v : a.start ≤ hi) (levels i : Nat)
    (h : AbsentIn a hi t levels i) :
    ∃ xs, xs.length = levels ∧ validCuts a hi t xs i = true := by
  induction levels generalizing i with
  | zero => exact ⟨[],rfl,rfl⟩
  | succ m ih =>
    obtain ⟨q,cut⟩ := certExists v (fun z => h i z (by omega) (by omega))
    obtain ⟨qs,len,cert⟩ := ih (i+1) (fun y x l e => h y x (by omega) (by omega))
    exact ⟨q::qs,by simp [len],by simp [validCuts,cutOk_spec,cut,cert]⟩
end Schedule
#print axioms Schedule.box_spec
#print axioms Schedule.cutOk_spec
#print axioms Schedule.range_sound
#print axioms Schedule.range_complete

/-! Controls: a fixed amount added in the first row only makes the fee fall at the change of row, and the table is refused. -/
example : Schedule.checkSeams ⟨0,[⟨1,0,0,1,1,7⟩]⟩ [⟨1,[]⟩] 3 0 = false := by decide
example : Schedule.checkSeams ⟨0,[]⟩ [⟨1,[]⟩] 3 0 = true := by decide
