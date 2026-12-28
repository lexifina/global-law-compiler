-- proof-id: pf-f77e24a5a121
import WllLemmas.Force
-- Spain, LOREG (Ley Organica 5/1985) art. 162: largest-remainder apportionment of the Congress.
-- Population: official padron figures at 1 January 2018 (basis of RD 129/2019), INE table 2852, 50 provinces in BOE annex order.
def pops : List Nat := [388786, 1838819, 709340, 328868, 1028244, 158498, 676376, 1128908, 5609350, 1149628, 357070, 396487, 1238714, 580229, 576898, 499100, 785240, 1119351, 197222, 720592, 761947, 912075, 254308, 519932, 219345, 638099, 463746, 432866, 331327, 6578079, 1641121, 1478509, 647554, 309293, 162035, 1109175, 941772, 315675, 331473, 1018510, 153342, 1939887, 88600, 795902, 134572, 687391, 2547986, 519851, 174549, 954811]
def total : Nat := pops.foldl (fun a b => a + b) 0
-- art. 162.3 with n seats to distribute (n = size - 102); returns seats per province including the 2-seat minimum of art. 162.2
def seats (n : Nat) : List Nat :=
  let fl := pops.map (fun p => p * n / total)
  let r := n - fl.foldl (fun a b => a + b) 0
  let rs := pops.map (fun p => p * n % total)
  (fl.zip rs).map (fun fx => fx.1 + 2 + (if (rs.filter (fun y => decide (y > fx.2))).length < r then 1 else 0))
-- every remainder distinct (no lot needed, art. 162.3 c is well defined) for every size 300..400
def distinctRems (n : Nat) : Bool := (pops.map (fun p => p * n % total)).Nodup
def lost (H : Nat) : Bool := ((seats (H - 102)).zip (seats (H - 101))).any (fun ab => decide (ab.2 < ab.1))
def alabamaSteps : List Nat := ((List.range 100).map (fun i => 300 + i)).filter lost

/-! The same apportionment with each intermediate list worked out once (`seatsF_eq`), for the kernel checks. -/
open WllLemmas.Force
attribute [local irreducible] total pops
noncomputable def seatsF {α : Type} (n : Nat) (go : List Nat → α) : α :=
  nat total fun t => nats (pops.map (fun p => p * n / t)) fun fl => nat (n - fl.foldl (fun a b => a + b) 0) fun r =>
    nats (pops.map (fun p => p * n % t)) fun rs =>
      nats ((fl.zip rs).map (fun fx => fx.1 + 2 + (if (rs.filter (fun y => decide (y > fx.2))).length < r then 1 else 0))) go
theorem seatsF_eq {α : Type} (n : Nat) (go : List Nat → α) : seatsF n go = go (seats n) := by
  simp only [seatsF, nat_eq, nats_eq]; rfl
noncomputable def lostF (H : Nat) : Bool :=
  nat (H - 102) fun a => nat (H - 101) fun b => seatsF a fun x => seatsF b fun y => (x.zip y).any (fun ab => decide (ab.2 < ab.1))
theorem lostF_eq (H : Nat) : lostF H = lost H := by simp only [lostF, nat_eq, seatsF_eq]; rfl
/-- Distinct members, checked on finished numbers. -/
def nodupB : List Nat → Bool
  | [] => true
  | x :: xs => xs.all (fun y => !(Nat.beq x y)) && nodupB xs
theorem nodupB_iff : ∀ l : List Nat, nodupB l = true ↔ l.Nodup
  | [] => by simp [nodupB]
  | x :: xs => by
    rw [nodupB, Bool.and_eq_true, nodupB_iff xs, List.nodup_cons, List.all_eq_true]
    refine and_congr_left fun _ => ⟨fun h hx => ?_, fun h y hy => ?_⟩
    · have := h x hx; simp at this
    · have : x ≠ y := fun e => h (e ▸ hy)
      show (!(Nat.beq x y)) = true
      cases e : Nat.beq x y
      · rfl
      · exact absurd (Nat.eq_of_beq_eq_true e) this
theorem nodupB_eq (l : List Nat) : nodupB l = decide l.Nodup := by
  rw [Bool.eq_iff_iff, nodupB_iff, decide_eq_true_iff]
noncomputable def distinctF (n : Nat) : Bool := nat total fun t => nats (pops.map (fun p => p * n % t)) nodupB
theorem distinctF_eq (n : Nat) : distinctF n = distinctRems n := by
  unfold distinctF distinctRems; simp only [nat_eq, nats_eq, nodupB_eq]

theorem reproduces_RD_129_2019 : seats 248 = [4, 12, 6, 4, 7, 3, 6, 8, 32, 8, 4, 4, 9, 5, 5, 5, 6, 8, 3, 6, 6, 7, 3, 5, 3, 5, 4, 4, 4, 37, 11, 10, 5, 4, 3, 8, 7, 4, 4, 7, 3, 12, 2, 6, 3, 6, 15, 5, 3, 7] := by
  refine of_decide_eq_true ((seatsF_eq 248 (fun s => decide (s = _))).symm.trans ?_)
  decide +kernel
theorem no_lot_300_400 : ((List.range 101).all (fun i => distinctRems (198 + i))) = true := by
  rw [← funext distinctF_eq]; decide +kernel
-- Alabama paradox: exactly these sizes H in [300,399] make some province lose a deputy when the Congress grows from H to H+1
theorem alabama_steps : alabamaSteps = [302, 331, 339, 353, 366, 369, 371, 378, 388] := by
  rw [alabamaSteps, ← funext lostF_eq]; decide +kernel
-- Leon (index 26): 5 deputies with 353 seats, 4 with 354
theorem leon_353_354 : (seats 251).getD 26 0 = 5 /\ (seats 252).getD 26 0 = 4 := by
  rw [← seatsF_eq 251 (·.getD 26 0), ← seatsF_eq 252 (·.getD 26 0)]; decide +kernel
#print axioms alabama_steps
#print axioms leon_353_354
#print axioms reproduces_RD_129_2019
#print axioms no_lot_300_400
