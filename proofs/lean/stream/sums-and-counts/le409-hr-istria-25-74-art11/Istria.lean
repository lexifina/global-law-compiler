-- proof-id: pf-6092f4411696
import WllLemmas.FixedRows
import WllLemmas.CapacitySum
open WllLemmas
namespace Istria
-- Art 1: “sistematizacija radnih mjesta i broj potrebnih službenika i namještenika”
-- Art 3: “Odsjek za pomorstvo, promet i infrastrukturu” (2),
-- “Odsjek za zaštitu prirode i okoliša” (3). Department-level group (1).
-- Art 11: “Redni ... broj ... radnog ... mjesta” / “Broj izvršitelja”.
-- Keys are (group, serial), not person IDs, category, rank or worksite.
abbrev Code := Nat × Nat
-- Art 11, literal layout including split lines in prereg/5.md.part00.
-- 1.1.–1.6.: “Pročelnik upravnog odjela” through “Stručni suradnik za opće poslove”
-- “1” “1” “1” “1” “1” “1”
-- 2.1.–2.9.: “Voditelj Odsjeka za pomorstvo,” through “Administrativni tajnik”
-- “1” “1” “1” “2” “2” “1” “2” “1” “1”
-- 3.1.–3.5.: “Voditelj Odsjeka za zaštitu prirode i okoliša” through
-- “Viši savjetnik za međunarodne projekte”: “1” “2” “4” “1” “1”
def rows : List (Code × Nat) :=
  [((1,1),1),((1,2),1),((1,3),1),((1,4),1),((1,5),1),((1,6),1),
   ((2,1),1),((2,2),1),((2,3),1),((2,4),2),((2,5),2),((2,6),1),
   ((2,7),2),((2,8),1),((2,9),1),
   ((3,1),1),((3,2),2),((3,3),4),((3,4),1),((3,5),1)]
-- Art 43: “stupa na snagu prvog dana od dana objave”, “prestaje važiti Pravilnik”
-- Time in days from publication in issue 25, this edition at commencement.
-- Art 41: “najkasnije u roku od 2 mjeseca” concerns individual decisions;
-- Art 7: “Popunjavanje ... u skladu s važećim godišnjim Planom prijema u službu.”
-- Neither delays creation of the schedule. No duty to hire. A person may
-- recur across any number of slots (or a slot be vacant). Arbitrary occupant
-- maps project to exactly the same establishment; no recruitment is asserted.
structure Plan where
  capacity : Code → Nat
  occupant : (c : Code) → Fin (capacity c) → Option Nat
-- Art 42 “koja nisu uređena ovim Pravilnikom”: art 11 expressly fixes this field.
def scheduled (day : Nat) (p : Plan) : Prop :=
  day = 1 ∧ (rows.map Prod.fst).Nodup ∧ ∀ r ∈ rows, p.capacity r.1 = r.2

def printed : Plan := ⟨fun c => (rows.lookup c).getD 0, fun _ _ => none⟩
theorem base : scheduled 1 printed := by
  refine ⟨rfl, by decide, ?_⟩
  simp only [rows, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  decide
-- “U Upravnom odjelu sistematizirana su 18 radnih mjesta sa 26 izvršitelja, kako slijedi:”
-- Relax the exact aggregate to an upper bound; ignore 18 entirely.
def fits (p : Plan) (reserve : Nat) : Prop :=
  (rows.map (fun r => p.capacity r.1)).sum + reserve ≤ 26

theorem conflict (d : Nat) (p : Plan) (reserve : Nat) (h : scheduled d p) :
    ¬ fits p reserve := by
  unfold fits
  rw [FixedRows.bound rows p.capacity h.2.2]
  have hs : (rows.map Prod.snd).sum = 27 := by decide
  omega

theorem witness : scheduled 1 printed ∧ ¬ fits printed 0 :=
  ⟨base, conflict 1 printed 0 base⟩
-- Adversarial alternative: if these were merely hiring ceilings, 26 fits.
theorem hiringOnly : CapacitySum.Reach (fun (r : Code × Nat) x => x ≤ r.2) rows 26 := by
  apply (CapacitySum.exactTotal (p := fun (r : Code × Nat) x => x ≤ r.2) Prod.snd (fun _ _ => Iff.rfl) rows 26).mpr
  decide
#print axioms base
#print axioms conflict
#print axioms witness
#print axioms hiringOnly
/-- Exact, with any further posts: the printed rows fit a total iff it is 27 or more. 26, the printed total, is the planted
fault and 27 the control. -/
theorem total_iff (total : Nat) : (∃ (capacity : Code → Nat) (reserve : Nat), (∀ r ∈ rows, capacity r.1 = r.2) ∧
    (rows.map (fun r => capacity r.1)).sum + reserve = total) ↔ 27 ≤ total :=
  FixedRows.total_with_reserve_iff rows (by decide) total
#print axioms total_iff
end Istria
