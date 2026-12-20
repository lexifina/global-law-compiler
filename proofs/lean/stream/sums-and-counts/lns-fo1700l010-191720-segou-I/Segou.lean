-- proof-id: pf-2ad5d89d70a3
import WllLemmas.FixedRows
namespace Segou
-- Décret 07-208/P-RM art 1 C, JO p1009, p:01k5mem1a
-- « STRUCTURES/ POSTES » « EFFECTIFS/ANNEES I II III IV V »
-- Ségou only. A position in the list identifies one post type, not one incumbent.
def grid : List (List Nat) := [ 
[1,1,1,1,1], -- 0 Directeur Prof./Ing.Con Civ/IAGR/VIE A 1 1 1 1 1
[1,1,1,1,1], -- 1 Directeur des Etudes Prof./Inf. Con Civ/IAGR VIE/Maître Tech. Constr. Civile/TAGR/TE A/B2 1 1 1 1 1
[1,1,1,1,1], -- 2 Chef des Travaux Prof./Ing. Con Civ./IAGR/VIE/ Maître/Tech. Constr. Civile/TAGR/TE A/B2 1 1 1 1 1
[1,1,1,1,1], -- 3 Surveillant général Prof./Ing. Con. Civ/Maître/ Tech. Constr. Civile A/B2 1 1 1 1 1
[1,1,1,1,1],
[1,1,1,1,1], -- 5 Secrétaire Sécret. Adm/Attach d’Adm. B2/B1 1 1 1 1 1
[1,1,1,1,1], -- 6 Planton Contractuel 1 1 1 1 1
[1,1,1,1,1], -- 7 Chargé de reprographie Contractuel 1 1 1 1 1
[1,1,1,1,1], -- 8 Chauffeur-mécanicien Contractuel 1 1 1 1 1
[1,1,1,1,1], -- 9 Infirmier Techn. de Santé/Agent Techn. de Santé B2/C 1 1 1 1 1
[1,1,1,1,1], -- 10 Chargé de Maintenance Tech. Constr. Civil/Ag. Constr Civiles B2/B1/C 1 1 1 1 1
[1,1,1,1,1], -- 11 Gardien Contractuel - 1 1 1 1 1
[1,1,1,1,1], -- 12 Magasinier Contractuel 1 1 1 1 1
[1,1,2,2,2], -- 13 Manœuvres Contractuel - 1 1 2 2 2
[4,4,4,4,4], -- 14 Chargé d’Agronomie Prof./Maître/TAGR A/B2 4 4 4 4 4
[3,3,4,4,4], -- 15 Chargé d’Electromécanique Prof./Ing Constr. Civ./Maître/Techn. Constr. Civiles A/B2/B1 3 3 4 4 4
[2,2,2,2,2], -- 16 Chargé de Techniques Alimentaires IAGR/Vét. Ing. Elev./TAGR/TE A/B2 2 2 2 2 2
[2,2,2,2,2], -- 17 Chargé de Microbiologie Prof./Maître A/B2 2 2 2 2 2
[4,4,4,4,4], -- 18 Chargé de Zootechnie Prof./VIE/Maître/TE A/B2 4 4 4 4 4
[2,2,2,2,2], -- 19 Chargé d’Electro-Froid Prof./Maître/Techn. Constr. Civiles A/B2/B1 2 2 2 2 2
[2,2,2,2,2], -- 20 Chargé de Français Prof./Maître A/B2 2 2 2 2 2
[1,1,1,1,1], -- 21 Chargé d’Histoire et Géographique Prof/Maître A/B2 1 1 1 1 1
[3,3,3,3,3], -- 22 Chargé de Mathématiques Prof./Ing. Constr. Civiles/Maître A/B2 3 3 3 3 3
[1,2,2,2,2], -- 23 Chargé de Physique-Chimie Prof./Ing. Constr. Civiles/Maître A/B2 1 2 2 2 2
[1,1,1,1,1], -- 24 Chargé d’Anglais Prof./Maître A/B2 1 1 1 1 1
[1,1,1,1,1], -- 25 Chargé de Législation – ECM Prof./Maître A/B2 1 1 1 1 1
[1,2,2,2,2], -- 26 Chargé de TIC Prof/Techn. Sup. Inform A/B2 1 2 2 2 2
[1,1,1,1,1], -- 27 Chargé d’EPS Maître B2 1 1 1 1 1
[2,2,2,2,2]] -- 28 Chargé de comptabilité Prof/Maître A/B2 2 2 2 2 2
def total : List Nat := [45,46,48,48,48] -- 29 TOTAL 45 46 48 48 48
-- « Le cadre organique (structures et effectifs) ... est défini et arrêté comme suit »
-- Article 2 concerns execution, not another condition on the printed schedule.
abbrev Year := Fin 5
def rows (y : Year) := (grid.map (fun line => line[y.val]!)).zipIdx.map Prod.swap
abbrev detail (y : Year) (f : Nat → Nat) := ∀ r ∈ rows y, f r.1 = r.2
def mass (y : Year) (f : Nat → Nat) := ((rows y).map (fun r => f r.1)).sum
-- « TOTAL » in the same year column of C
abbrev margin (y : Year) (f : Nat → Nat) := mass y f = total[y.val]!
abbrev consistent (y : Year) (f : Nat → Nat) := detail y f ∧ margin y f
def printed (y : Year) (i : Nat) := (grid[i]?.getD [])[y.val]?.getD 0
set_option maxRecDepth 8000
set_option maxHeartbeats 2000000
-- independent admissible detail, then an alternative meeting only the aggregate
example : grid.length = 29 ∧ grid.all (fun r => r.length == 5) = true ∧
    ((rows 0).map Prod.fst).Nodup := by decide
theorem base : detail 0 (printed 0) := by decide +kernel
def shifted (i : Nat) := if i = 26 then 2 else printed 0 i
example : margin 0 shifted ∧ ¬detail 0 shifted := by decide +kernel
example : consistent 1 (printed 1) := by decide +kernel
example : mass 0 (printed 0) = 44 := by decide
-- arbitrary lawful detail assignment, not just the example
theorem incompatible (y : Year) (gap : ((rows y).map Prod.snd).sum < total[y.val]!)
    (f : Nat → Nat) (h : consistent y f) : False := by
  have upper := (WllLemmas.FixedRows.bound (rows y) f h.1 0
    ((rows y).map Prod.snd).sum).mpr (by simp)
  change mass y f + 0 ≤ _ at upper
  rw [Nat.add_zero, h.2] at upper
  exact Nat.not_le_of_lt gap upper
theorem published : ∀ f, ¬consistent 0 f := incompatible 0 (by decide)
#print axioms base
#print axioms published
end Segou
