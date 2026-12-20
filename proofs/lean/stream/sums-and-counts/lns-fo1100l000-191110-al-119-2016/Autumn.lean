-- proof-id: pf-fdc356655858
import WllLemmas.FixedRows
namespace Autumn
-- QBZ Vendim 119, p:000a21xc1, Table 1: “Kodi i institucionit” and
-- “Numri i praktikantëve me kontratë të përkohshme për periudhën 15 shtator - 31 dhjetor 2016”.
-- Quoted rows: code, name, spring (unused), autumn.
def rows : List (Nat × Nat) := [
  (1011002, 56), -- 1011002 Drejtoria Arsimore Rajonale Berat 56 56
  (1011006, 40), -- 1011006 Drejtoria Arsimore Rajonale Dibër 40 40
  (1011007, 86), -- 1011007 Drejtoria Arsimore Rajonale Durrës 86 86
  (1011008, 104), -- 1011008 Drejtoria Arsimore Rajonale Elbasan 104 104
  (1011009, 83), -- 1011009 Drejtoria Arsimore Rajonale Fier 83 83
  (1011011, 21), -- 1011011 Drejtoria Arsimore Rajonale Gjirokastër 21 21
  (1011015, 63), -- 1011015 Drejtoria Arsimore Rajonale Korçë 63 63
  (1011018, 37), -- 1011018 Drejtoria Arsimore Rajonale Kukës 37 37
  (1011020, 35), -- 1011020 Drejtoria Arsimore Rajonale Lezhë 35 35
  (1011033, 90), -- 1011033 Drejtoria Arsimore Rajonale Shkodër 90 90
  (1011035, 157), -- 1011035 Drejtoria Arsimore e Qytetit Tiranë 157 157
  (1011036, 67), -- 1011036 Drejtoria Arsimore e Qarkut Tiranë 67 67
  (1011038, 74), -- 1011038 Drejtoria Arsimore Rajonale Vlorë 74 74
  (1011088, 15), -- 1011088 Zyra Arsimore Kuçovë 15 15
  (1011089, 13), -- 1011089 Zyra Arsimore Skrapar 13 13
  (1011090, 20), -- 1011090 Zyra Arsimore Bulqizë 20 20
  (1011092, 31), -- 1011092 Zyra Arsimore Mat 31 31
  (1011096, 32), -- 1011096 Zyra Arsimore Krujë 32 32
  (1011100, 22), -- 1011100 Zyra Arsimore Gramsh 22 22
  (1011101, 40), -- 1011101 Zyra Arsimore Librazhd 40 40
  (1011102, 16), -- 1011102 Zyra Arsimore Peqin 16 16
  (1011105, 66), -- 1011105 Zyra Arsimore Lushnjë 66 66
  (1011106, 16), -- 1011106 Zyra Arsimore Mallakastër 16 16
  (1011109, 14), -- 1011109 Zyra Arsimore Përmet 14 14
  (1011110, 19), -- 1011110 Zyra Arsimore Tepelenë 19 19
  (1011111, 14), -- 1011111 Zyra Arsimore Devoll 14 14
  (1011112, 8), -- 1011112 Zyra Arsimore Kolonjë 8 8
  (1011117, 37), -- 1011117 Zyra Arsimore Pogradec 37 37
  (1011118, 12), -- 1011118 Zyra Arsimore Has 12 12
  (1011120, 20), -- 1011120 Zyra Arsimore Tropojë 20 20
  (1011121, 26), -- 1011121 Zyra Arsimore Kurbin 26 26
  (1011123, 18), -- 1011123 Zyra Arsimore Mirditë 18 18
  (1011124, 20), -- 1011124 Zyra Arsimore Malësia e Madhe 20 20
  (1011125, 16), -- 1011125 Zyra Arsimore Pukë 16 16
  (1011130, 36), -- 1011130 Zyra Arsimore Kavajë 36 36
  (1011132, 7), -- 1011132 Zyra Arsimore Delvinë 7 7
  (1011133, 16), -- 1011133 Zyra Arsimore Sarandë 16 16
  (1011159, 51)] -- 1011159 Zyra Arsimore Kamzë, Tiranë 51 51
-- Pt 1 “për sistemin arsimor parauniversitar ... periudhën 15 shtator-31 dhjetor 2016”
-- Pt 5 “Ky vendim hyn në fuqi pas botimit në Fletoren Zyrtare”
-- Scope: printed schedule for that period after publication; dates as YYYYMMDD.
structure Term where
  first : Nat
  last : Nat
  preUniversity : Bool
def applies (t : Term) := t.first = 20160915 ∧ t.last = 20161231 ∧ t.preUniversity = true
-- Pt 2 “sipas njësive arsimore vendore ... është sipas tabelës nr. 1, që i bashkëlidhet këtij vendimi dhe është pjesë përbërëse e tij.”
def localPlan (t : Term) (f : Nat → Nat) := applies t ∧ ∀ r ∈ rows, f r.1 = r.2
-- Table 1 “TOTALI 1,500 1,500”, autumn column. Pt 1 “është 1 500 (një mijë e pesëqind) praktikantë.”
def total (f : Nat → Nat) := (rows.map (fun r => f r.1)).sum = 1500
def fall : Term := ⟨20160915,20161231,true⟩
def listed (code : Nat) := (rows.lookup code).getD 0
set_option maxRecDepth 8000
set_option maxHeartbeats 2000000
theorem possible : localPlan fall listed := by
  refine ⟨by unfold applies fall; decide, ?_⟩
  have h : rows.all (fun r => listed r.1 == r.2) = true := by decide
  exact fun r hr => eq_of_beq (List.all_eq_true.mp h r hr)
theorem conflict (t : Term) (f : Nat → Nat) (h : localPlan t f) : ¬ total f := by
  intro impossible
  have b := (WllLemmas.FixedRows.bound rows f h.2 0 1498).mpr (by decide)
  unfold total at impossible
  omega
theorem exampleFall : ¬ total listed := conflict fall listed possible
#print axioms possible
#print axioms conflict
#print axioms exampleFall
end Autumn
