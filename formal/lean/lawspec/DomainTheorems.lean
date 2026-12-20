import AllTheorems
import LiveAudit
open Juris
namespace Hit
-- Each certificate supplies the entire dependent tuple of leading arguments.
-- Synthetic points demonstrate consistency, not the truth of a reading.
theorem Juris_enum_complete : canApply% Juris.enum_complete := ⟨[], fun _ => true, trivial⟩
theorem Juris_covers : canApply% Juris.covers := ⟨[], fun _ => true, trivial⟩
theorem Juris_sat_spec : canApply% Juris.sat_spec := ⟨[], trivial⟩
theorem Juris_fixed_local : canApply% Juris.fixed_local := ⟨[], fun _ => false, fun _ => false, by simp, by simp [fixes], trivial⟩
theorem Juris_representative : canApply% Juris.representative := ⟨[], fun _ => false, by simp [fixes], trivial⟩
theorem Juris_fixed_spec : canApply% Juris.fixed_spec := ⟨[], trivial⟩
theorem Juris_join_exact : canApply% Juris.join_exact := ⟨[], ⟨fun _ _ _ => True, fun _ _ => True, fun _ _ => True, fun _ _ _ _ => False, fun _ _ => False, fun _ => True⟩, trivial⟩
theorem Juris_robust_lead : canApply% Juris.robust_lead := ⟨Unit, fun _ => True, fun _ => True, by simp [robust], trivial⟩
theorem Juris_finite_readings : canApply% Juris.finite_readings := ⟨Unit, [()], fun _ => True, fun _ => True, fun _ => true, by simp, by simp, trivial⟩
theorem Juris_missing_fact : canApply% Juris.missing_fact := ⟨Bool, Unit, fun _ => (), fun x => x = true, true, false, rfl, rfl, by decide, trivial⟩
theorem Juris_flat : canApply% Juris.flat := ⟨True, [], [], trivial⟩
theorem Juris_return_exception : canApply% Juris.return_exception := trivial
theorem Juris_tie_criterion : canApply% Juris.tie_criterion := ⟨[(1,false)], (1,false), by simp [top], trivial⟩
theorem Juris_duplicate_spec : canApply% Juris.duplicate_spec := ⟨Nat, inferInstance, [], trivial⟩
theorem Juris_adjacent_spec : canApply% Juris.adjacent_spec := ⟨Nat, fun _ _ => true, [], trivial⟩
theorem Juris_jump_spec : canApply% Juris.jump_spec := ⟨[], trivial⟩
theorem Juris_doubled_spec : canApply% Juris.doubled_spec := ⟨Nat, inferInstance, [], trivial⟩
theorem Juris_omission_spec : canApply% Juris.omission_spec := ⟨Nat, inferInstance, [], [], trivial⟩
theorem Juris_compare_spec : canApply% Juris.compare_spec := ⟨Nat, inferInstance, 0, 0, trivial⟩
theorem Juris_calendar_spec : canApply% Juris.calendar_spec := ⟨1, 1, 1, trivial⟩
theorem Juris_left_shift : canApply% Juris.left_shift := ⟨1, 1, [], by decide, by simp, trivial⟩
theorem Juris_gap_cuts : canApply% Juris.gap_cuts := ⟨(1,2), [], trivial⟩
theorem Juris_miss_spec : canApply% Juris.miss_spec := ⟨(1,2), 1, trivial⟩
theorem Juris_gap_verified : canApply% Juris.gap_verified := ⟨(1,2), [], trivial⟩
theorem Juris_greatest_lower : canApply% Juris.greatest_lower := ⟨(1,2), [], trivial⟩
theorem Juris_helly1 : canApply% Juris.helly1 := ⟨[], trivial⟩
theorem Juris_not_halfplanes : canApply% Juris.not_halfplanes := trivial
theorem Juris_part_pair : canApply% Juris.part_pair := ⟨Unit, Unit, fun _ => True, fun _ => True, fun _ => false, by simp [localTo], by simp [localTo], trivial⟩
theorem Juris_component_core : canApply% Juris.component_core := ⟨Unit, Unit, Unit, fun _ _ => True, fun _ => (), by simp, trivial⟩
theorem Juris_inconsistent_subset : canApply% Juris.inconsistent_subset := ⟨Unit, Unit, [fun _ => False], [fun _ => False], by simp, by simp, trivial⟩
theorem Juris_path_sound : canApply% Juris.path_sound := ⟨Unit, fun _ _ _ => False, (), (), 0, .nil (), fun _ => 0, by simp, trivial⟩
theorem Juris_negative_cycle : canApply% Juris.negative_cycle := ⟨Unit, fun _ _ x => x = -1, (), -1, .step (a := -1) rfl (.nil ()), by decide, trivial⟩
theorem Juris_complements : canApply% Juris.complements := ⟨[], trivial⟩
theorem Juris_ring : canApply% Juris.ring := ⟨[], trivial⟩
theorem Juris_anchor : canApply% Juris.anchor := ⟨[], false, trivial⟩
theorem Juris_least_closed : canApply% Juris.least_closed := ⟨Unit, fun x => x, fun _ _ h => h, trivial⟩
theorem Juris_rup_spec : canApply% Juris.rup_spec := ⟨#[[(1,true)]], fun _ => true, by simp [known], [(1,true)], [0], by decide, trivial⟩
theorem Juris_from_trace : canApply% Juris.from_trace := ⟨[[]], [([],[0])], by decide, trivial⟩
theorem Juris_from_state : canApply% Juris.from_state := ⟨[[(1,true)]], fun _ => true, by decide, trivial⟩
theorem Juris_prefixes_ok : canApply% Juris.prefixes_ok := ⟨[], 1, trivial⟩
theorem Juris_balance_spec : canApply% Juris.balance_spec := ⟨[], trivial⟩
theorem Juris_weekday_spec : canApply% Juris.weekday_spec := ⟨1, 1, 1, 0, by decide, trivial⟩
theorem Juris_defeat_spec : canApply% Juris.defeat_spec := ⟨[], trivial⟩
theorem Juris_touch_spec : canApply% Juris.touch_spec := ⟨(1,2), (1,2), trivial⟩
theorem Juris_empty_spec : canApply% Juris.empty_spec := ⟨[], trivial⟩
theorem Juris_overlap_spec : canApply% Juris.overlap_spec := ⟨[], trivial⟩
theorem Juris_fit_time : canApply% Juris.fit_time := ⟨[1], [2], by simp, trivial⟩
theorem Juris_remove_time : canApply% Juris.remove_time := ⟨1, [], trivial⟩
theorem Juris_eliminate_all : canApply% Juris.eliminate_all := ⟨[0], [(0,0,0)], by simp, trivial⟩
theorem Juris_diff_spec : canApply% Juris.diff_spec := ⟨[], trivial⟩
theorem Juris_absent_spec : canApply% Juris.absent_spec := ⟨Nat, inferInstance, 0, [], trivial⟩
theorem Juris_omitted_spec : canApply% Juris.omitted_spec := ⟨Nat, inferInstance, [], [], trivial⟩
theorem Juris_lists_spec : canApply% Juris.lists_spec := ⟨Nat, inferInstance, [], [], trivial⟩
theorem Juris_ages_spec : canApply% Juris.ages_spec := ⟨1, 1, trivial⟩
theorem Juris_limit_spec : canApply% Juris.limit_spec := ⟨1, 1, trivial⟩
theorem Juris_floor_spec : canApply% Juris.floor_spec := ⟨1, 1, trivial⟩
theorem Juris_out_spec : canApply% Juris.out_spec := ⟨1, 1, 1, trivial⟩
theorem Juris_void_spec : canApply% Juris.void_spec := ⟨1, trivial⟩
theorem Juris_year_spec : canApply% Juris.year_spec := ⟨[], trivial⟩
theorem Juris_tally_spec : canApply% Juris.tally_spec := ⟨1, [], trivial⟩
theorem Juris_sum_spec : canApply% Juris.sum_spec := ⟨1, [], trivial⟩
theorem Juris_accrues_pow : canApply% Juris.accrues_pow := ⟨1, 1, 1, 1, trivial⟩
theorem Juris_product_spec : canApply% Juris.product_spec := ⟨1, 1, 1, 1, 1, trivial⟩
theorem Juris_neither_spec : canApply% Juris.neither_spec := ⟨1, 1, trivial⟩
theorem Juris_both_spec : canApply% Juris.both_spec := ⟨1, 1, trivial⟩
theorem Juris_chain : canApply% Juris.chain := ⟨0, 0, 0, [], .stay 0, .stay 0, trivial⟩
theorem Juris_extend : canApply% Juris.extend := ⟨0, 0, 0, 0, [], .stay 0, trivial⟩
theorem Juris_bypass : canApply% Juris.bypass := ⟨1, 1, 1, 1, [], trivial⟩
theorem Juris_conn_spec : canApply% Juris.conn_spec := ⟨[], 1, 1, trivial⟩
theorem Juris_reach_spec : canApply% Juris.reach_spec := ⟨1, 1, [], trivial⟩
theorem Juris_cycle_spec : canApply% Juris.cycle_spec := ⟨[], trivial⟩
theorem Juris_cut_spec : canApply% Juris.cut_spec := ⟨[], 1, 1, trivial⟩
theorem Juris_path_yes : canApply% Juris.path_yes := ⟨[(0,1)], 0, 1, [0], by decide, trivial⟩
theorem Juris_loop_yes : canApply% Juris.loop_yes := ⟨[(0,0)], 0, 0, [], by decide, by decide, trivial⟩
theorem Juris_loop_no : canApply% Juris.loop_no := ⟨[(0,1)], id, by decide, trivial⟩
theorem Juris_path_no : canApply% Juris.path_no := ⟨[], 0, 1, fun i => i == 0, by decide, trivial⟩
theorem Juris_sum_negative : canApply% Juris.sum_negative := ⟨[], fun _ => 0, by simp, 0, 0, -1, [], by decide, trivial⟩
theorem Juris_time_no : canApply% Juris.time_no := ⟨[(1,1,-1)], 1, [0], by decide, trivial⟩
theorem Juris_time_yes : canApply% Juris.time_yes := ⟨[(0,1,0)], fun _ => 0, by decide, trivial⟩
theorem nonunique_spec : canApply% nonunique_spec := ⟨false, false, trivial⟩
theorem fallsShort_spec : canApply% fallsShort_spec := ⟨1, 1, false, trivial⟩
theorem cycleCert_sound : canApply% cycleCert_sound := ⟨[(1,1)], 1, 1, [], by decide, trivial⟩
theorem endCert_sound : canApply% endCert_sound := ⟨[(1,2)], 1, 2, [0], [], by decide, trivial⟩
theorem joint_spec : canApply% joint_spec := ⟨1, 1, trivial⟩
theorem pair_cells_spec : canApply% pair_cells_spec := ⟨1, 1, 1, 1, trivial⟩
theorem same_spec : canApply% same_spec := ⟨1, 1, trivial⟩
theorem swallow_spec : canApply% swallow_spec := ⟨1, 1, 0, 2, by decide, trivial⟩
theorem Bridge_seq : canApply% Bridge.seq := ⟨[], trivial⟩
theorem Bridge_band : canApply% Bridge.band := ⟨[], trivial⟩
theorem Bridge_bandDifference : canApply% Bridge.bandDifference := ⟨1, 1, 1, 1, trivial⟩
theorem Bridge_cal : canApply% Bridge.cal := ⟨[], trivial⟩
theorem Bridge_week : canApply% Bridge.week := ⟨[], trivial⟩
theorem Extra_liftVote : canApply% Extra.liftVote := ⟨true, true, True, by simp, trivial⟩
theorem Extra_three : canApply% Extra.three := ⟨[], false, trivial⟩
theorem Extra_four : canApply% Extra.four := ⟨[], false, trivial⟩
theorem Extra_six : canApply% Extra.six := ⟨[], false, trivial⟩
theorem Extra_seven : canApply% Extra.seven := ⟨[], false, trivial⟩
theorem Extra_eight : canApply% Extra.eight := ⟨[], false, trivial⟩
theorem Extra_nine : canApply% Extra.nine := ⟨[], false, trivial⟩
theorem Extra_nineOrdered : canApply% Extra.nineOrdered := ⟨1, 1, 0, 2, by decide, trivial⟩
theorem Extra_ten : canApply% Extra.ten := ⟨[], false, trivial⟩
theorem Extra_thirteen : canApply% Extra.thirteen := ⟨[], false, trivial⟩
theorem Extra_fourteen : canApply% Extra.fourteen := ⟨[], false, trivial⟩
theorem Extra_fifteen : canApply% Extra.fifteen := ⟨[], false, trivial⟩
theorem Extra_parseFlatten : canApply% Extra.parseFlatten := ⟨[], trivial⟩
theorem Extra_flattenParse : canApply% Extra.flattenParse := ⟨[1,2], [(1,2)], by decide, trivial⟩
theorem Extra_unique : canApply% Extra.unique := ⟨[], [], trivial⟩
theorem Extra_twelve : canApply% Extra.twelve := ⟨[], false, trivial⟩
theorem Extra_positive : canApply% Extra.positive := ⟨1, 1, 1, [(1,1)], [], [], by unfold Extra.witness; decide, trivial⟩
theorem Extra_routeSound : canApply% Extra.routeSound := ⟨1, 1, 1, 1, [1,1], by decide, trivial⟩
theorem Contract_one : canApply% Contract.one := ⟨[], false, trivial⟩
theorem Contract_two : canApply% Contract.two := ⟨[], false, trivial⟩
theorem Contract_five : canApply% Contract.five := ⟨[], false, trivial⟩
theorem Contract_eleven : canApply% Contract.eleven := ⟨[], false, trivial⟩
theorem Contract_all : canApply% Contract.all := ⟨[], false, trivial⟩
theorem Contract_rejected : canApply% Contract.rejected := ⟨[], trivial⟩
theorem Numbering_correct : canApply% Numbering.correct := ⟨[1,2], trivial⟩
theorem Bounds_correct : canApply% Bounds.correct := ⟨(1,2,3,4), trivial⟩
theorem Calendar_correct : canApply% Calendar.correct := ⟨(1,1,1), trivial⟩
theorem Week_correct : canApply% Week.correct := ⟨(1,1,1,0), trivial⟩
theorem Numbering_sent : canApply% Numbering.sent := ⟨[], false, trivial⟩
theorem Bounds_sent : canApply% Bounds.sent := ⟨[], false, trivial⟩
theorem Calendar_sent : canApply% Calendar.sent := ⟨[], false, trivial⟩
theorem Week_sent : canApply% Week.sent := ⟨[], false, trivial⟩
end Hit
