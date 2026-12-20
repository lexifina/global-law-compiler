-- proof-id: pf-0cea4df4bb97
import Worlds
import Proof
namespace Natl
set_option maxRecDepth 200000

/-- Born in bh; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (236 such parent pairs in both readings). -/
theorem defect_bh_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (209 such parent pairs in both readings). -/
theorem defect_bs_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (242 such parent pairs in both readings). -/
theorem defect_de_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 7, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 6, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (209 such parent pairs in both readings). -/
theorem defect_gb_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 11, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 9, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (242 such parent pairs in both readings). -/
theorem defect_jp_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 16, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 13, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (216 such parent pairs in both readings). -/
theorem defect_kw_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 18, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 15, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (238 such parent pairs in both readings). -/
theorem defect_np_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 24, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 20, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (236 such parent pairs in both readings). -/
theorem defect_om_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 21, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (216 such parent pairs in both readings). -/
theorem defect_qa_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 27, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 23, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (236 such parent pairs in both readings). -/
theorem defect_sz_mfore_ffore :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 0), 29, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 0), 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother foreign, father national (e.g. mother ar, father bh): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_bh_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = (.nat 2)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = (.nat 2)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 2), 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 2), 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother foreign, father national (e.g. mother ar, father bs): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_bs_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = (.nat 4)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = (.nat 4)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 4), 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 4), 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother foreign, father national (e.g. mother ar, father de): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_de_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = (.nat 0) ∧ x.f = (.nat 7)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = (.nat 0) ∧ x.f = (.nat 6)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 7), 7, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 6), 6, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother foreign, father national (e.g. mother ar, father gb): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_gb_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = (.nat 0) ∧ x.f = (.nat 11)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = (.nat 0) ∧ x.f = (.nat 9)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 11), 11, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 9), 9, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother foreign, father national (e.g. mother ar, father jp): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_jp_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = (.nat 0) ∧ x.f = (.nat 16)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = (.nat 0) ∧ x.f = (.nat 13)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 16), 16, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 13), 13, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother foreign, father national (e.g. mother ar, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_kw_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 0) ∧ x.f = (.nat 18)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 0) ∧ x.f = (.nat 15)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 18), 18, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 15), 15, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother foreign, father national (e.g. mother ar, father np): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_np_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = (.nat 0) ∧ x.f = (.nat 24)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = (.nat 0) ∧ x.f = (.nat 20)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 24), 24, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 20), 20, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother foreign, father national (e.g. mother ar, father om): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_om_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = (.nat 25)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = (.nat 0) ∧ x.f = (.nat 21)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 25), 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 21), 21, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother foreign, father national (e.g. mother ar, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_qa_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 0) ∧ x.f = (.nat 27)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 0) ∧ x.f = (.nat 23)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 27), 27, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 23), 23, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_bh_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_bs_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (14 such parent pairs in both readings). -/
theorem defect_de_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 7, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 6, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_gb_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 11, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 9, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (14 such parent pairs in both readings). -/
theorem defect_jp_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 16, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 13, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_kw_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 18, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 15, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (14 such parent pairs in both readings). -/
theorem defect_np_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 24, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 20, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_om_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 21, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_qa_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 27, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 23, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_sz_mfore_fstat :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .stateless, 29, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .stateless, 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother foreign, father national (e.g. mother ar, father sz): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_sz_mfore_fnati :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = (.nat 0) ∧ x.f = (.nat 29)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = (.nat 25)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), (.nat 29), 29, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), (.nat 25), 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_bh_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 2, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_bs_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 4, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_de_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 7, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 6, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_gb_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 11, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 9, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_jp_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 16, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 13, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_kw_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 18, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 15, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_np_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 24, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 20, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_om_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 21, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_qa_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 27, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 23, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_sz_mfore_funkn :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 0) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 0), .unknown, 29, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 0), .unknown, 25, 0, 0, false, false, true, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother national, father foreign (e.g. mother bh, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (6 such parent pairs in both readings). -/
theorem defect_bh_mnati_ffore :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 2) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 2) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 2), (.nat 0), 2, 0, 0, false, true, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 2), (.nat 0), 2, 0, 0, false, true, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother national, father stateless (e.g. mother bh, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mnati_fstat :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 2) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = (.nat 2) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 2), .stateless, 2, 0, 0, false, true, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 2), .stateless, 2, 0, 0, false, true, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother national, father foreign (e.g. mother kw, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_kw_mnati_ffore :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 18) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 15) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 18), (.nat 0), 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 15), (.nat 0), 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother national, father national (e.g. mother kw, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mnati_fnati :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 18) ∧ x.f = (.nat 18)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 15) ∧ x.f = (.nat 15)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 18), (.nat 18), 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 15), (.nat 15), 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother national, father stateless (e.g. mother kw, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mnati_fstat :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 18) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 15) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 18), .stateless, 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 15), .stateless, 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother national, father unknown (e.g. mother kw, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mnati_funkn :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = (.nat 18) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = (.nat 15) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 18), .unknown, 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 15), .unknown, 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother national, father foreign (e.g. mother np, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (4 such parent pairs in both readings). -/
theorem defect_np_mnati_ffore :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = (.nat 24) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = (.nat 20) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 24), (.nat 0), 24, 0, 0, true, false, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 20), (.nat 0), 20, 0, 0, true, false, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother national, father foreign (e.g. mother om, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (6 such parent pairs in both readings). -/
theorem defect_om_mnati_ffore :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 25) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = (.nat 21) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 25), (.nat 0), 25, 0, 0, false, true, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 21), (.nat 0), 21, 0, 0, false, true, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother national, father stateless (e.g. mother om, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mnati_fstat :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 25) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = (.nat 21) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 25), .stateless, 25, 0, 0, false, true, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 21), .stateless, 21, 0, 0, false, true, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother national, father foreign (e.g. mother qa, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_qa_mnati_ffore :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 27) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 23) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 27), (.nat 0), 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 23), (.nat 0), 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother national, father national (e.g. mother qa, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mnati_fnati :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 27) ∧ x.f = (.nat 27)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 23) ∧ x.f = (.nat 23)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 27), (.nat 27), 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 23), (.nat 23), 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother national, father stateless (e.g. mother qa, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mnati_fstat :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 27) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 23) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 27), .stateless, 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 23), .stateless, 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother national, father unknown (e.g. mother qa, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mnati_funkn :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = (.nat 27) ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = (.nat 23) ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 27), .unknown, 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 23), .unknown, 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bh_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bs_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_de_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_gb_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_jp_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 16, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 13, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_kw_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_np_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_om_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_qa_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_sz_mstat_ffore :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 0), 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother stateless, father national (e.g. mother s, father bh): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = (.nat 2)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = (.nat 2)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother stateless, father national (e.g. mother s, father bs): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = (.nat 4)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = (.nat 4)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother stateless, father national (e.g. mother s, father de): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .stateless ∧ x.f = (.nat 7)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .stateless ∧ x.f = (.nat 6)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 7), 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 6), 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother stateless, father national (e.g. mother s, father gb): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .stateless ∧ x.f = (.nat 11)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .stateless ∧ x.f = (.nat 9)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 11), 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 9), 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother stateless, father national (e.g. mother s, father jp): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = .stateless ∧ x.f = (.nat 16)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = .stateless ∧ x.f = (.nat 13)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 16), 16, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 13), 13, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother stateless, father national (e.g. mother s, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .stateless ∧ x.f = (.nat 18)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .stateless ∧ x.f = (.nat 15)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 18), 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 15), 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother stateless, father national (e.g. mother s, father np): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .stateless ∧ x.f = (.nat 24)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .stateless ∧ x.f = (.nat 20)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 24), 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 20), 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother stateless, father national (e.g. mother s, father om): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = (.nat 25)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .stateless ∧ x.f = (.nat 21)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 21), 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother stateless, father national (e.g. mother s, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .stateless ∧ x.f = (.nat 27)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .stateless ∧ x.f = (.nat 23)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 27), 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 23), 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mstat_fstat :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .stateless, 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother stateless, father national (e.g. mother s, father sz): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mstat_fnati :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .stateless ∧ x.f = (.nat 29)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = (.nat 25)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, (.nat 29), 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 16, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 13, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mstat_funkn :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .stateless ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.stateless, .unknown, 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.stateless, .unknown, 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother national, father foreign (e.g. mother sz, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (6 such parent pairs in both readings). -/
theorem defect_sz_mnati_ffore :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = (.nat 29) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 25) ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 29), (.nat 0), 29, 0, 0, false, true, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 25), (.nat 0), 25, 0, 0, false, true, false, true, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother national, father stateless (e.g. mother sz, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mnati_fstat :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = (.nat 29) ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = (.nat 25) ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨(.nat 29), .stateless, 29, 0, 0, false, true, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨(.nat 25), .stateless, 25, 0, 0, false, true, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bh_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bs_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_de_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_gb_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_jp_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 16, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 13, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_kw_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_np_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_om_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_qa_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_sz_munkn_ffore :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .unknown ∧ x.f = (.nat 0)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 0), 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother unknown, father national (e.g. mother u, father bh): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .unknown ∧ x.f = (.nat 2)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .unknown ∧ x.f = (.nat 2)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother unknown, father national (e.g. mother u, father bs): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = (.nat 4)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = (.nat 4)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother unknown, father national (e.g. mother u, father de): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .unknown ∧ x.f = (.nat 7)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .unknown ∧ x.f = (.nat 6)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 7), 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 6), 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother unknown, father national (e.g. mother u, father gb): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .unknown ∧ x.f = (.nat 11)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .unknown ∧ x.f = (.nat 9)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 11), 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 9), 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother unknown, father national (e.g. mother u, father jp): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = .unknown ∧ x.f = (.nat 16)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = .unknown ∧ x.f = (.nat 13)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 16), 16, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 13), 13, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother unknown, father national (e.g. mother u, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .unknown ∧ x.f = (.nat 18)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .unknown ∧ x.f = (.nat 15)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 18), 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 15), 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother unknown, father national (e.g. mother u, father np): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .unknown ∧ x.f = (.nat 24)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .unknown ∧ x.f = (.nat 20)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 24), 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 20), 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother unknown, father national (e.g. mother u, father om): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .unknown ∧ x.f = (.nat 25)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .unknown ∧ x.f = (.nat 21)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 21), 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother unknown, father national (e.g. mother u, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .unknown ∧ x.f = (.nat 27)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .unknown ∧ x.f = (.nat 23)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 27), 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 23), 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bh; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 2 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in de; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 7 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 6 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 7, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 6, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in gb; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 11 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 9 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 11, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 9, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in jp; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 16 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 13 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 16, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 13, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in kw; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 18 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 15 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 18, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 15, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in np; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 24 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 20 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 24, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 20, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in om; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 21 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 21, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in qa; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 27 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 23 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 27, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 23, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_munkn_fstat :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .unknown ∧ x.f = .stateless) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .stateless, 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in sz; mother unknown, father national (e.g. mother u, father sz): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_munkn_fnati :
    (∃ x, WF x ∧ (x.b = 29 ∧ x.m = .unknown ∧ x.f = (.nat 29)) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 25 ∧ x.m = .unknown ∧ x.f = (.nat 25)) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, (.nat 29), 29, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

/-- Born in bs; mother unknown, father unknown (e.g. mother u, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_munkn_funkn :
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = .unknown) ∧ ¬ Covered worldR1 oOpt x) ∧
    (∃ x, WF x ∧ (x.b = 4 ∧ x.m = .unknown ∧ x.f = .unknown) ∧ ¬ Covered worldR2 oOpt x) :=
  ⟨⟨⟨.unknown, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩,
   ⟨⟨.unknown, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩, (wf_iff _).mp (by decide), by decide, fun h => absurd ((covered_iff _ _ _).mpr h) (by decide +kernel)⟩⟩

end Natl
