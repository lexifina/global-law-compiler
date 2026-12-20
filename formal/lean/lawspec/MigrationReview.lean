import DomainTheorems
import Audit
import DispatchTheorems
import Main
#assert_spec_module Sequence
#assert_spec_module Cells
#assert_spec_module Civil
#assert_spec_module Numbering
#assert_spec_module Bounds
#assert_spec_module Calendar
#assert_spec_module Week
#assert_spec_module Page
#assert_spec_module Library
#assert_spec_module Certificates
#assert_spec_module Main
#assert_spec_module Packets
#assert_spec_module Extra
#assert_spec_module AllPackets
#assert_statement Juris.enum_complete
#assert_statement Juris.covers
#assert_statement Juris.sat_spec
#assert_statement Juris.fixed_local
#assert_statement Juris.representative
#assert_statement Juris.fixed_spec
#assert_statement Juris.join_exact
#assert_statement Juris.robust_lead
#assert_statement Juris.finite_readings
#assert_statement Juris.missing_fact
#assert_statement Juris.flat
#assert_statement Juris.return_exception
#assert_statement Juris.tie_criterion
#assert_statement Juris.duplicate_spec
#assert_statement Juris.adjacent_spec
#assert_statement Juris.jump_spec
#assert_statement Juris.doubled_spec
#assert_statement Juris.omission_spec
#assert_statement Juris.compare_spec
#assert_statement Juris.calendar_spec
#assert_statement Juris.left_shift
#assert_statement Juris.gap_cuts
#assert_statement Juris.miss_spec
#assert_statement Juris.gap_verified
#assert_statement Juris.greatest_lower
#assert_statement Juris.helly1
#assert_statement Juris.not_halfplanes
#assert_statement Juris.part_pair
#assert_statement Juris.component_core
#assert_statement Juris.inconsistent_subset
#assert_statement Juris.path_sound
#assert_statement Juris.negative_cycle
#assert_statement Juris.complements
#assert_statement Juris.ring
#assert_statement Juris.anchor
#assert_statement Juris.least_closed
#assert_statement Juris.rup_spec
#assert_statement Juris.replay_spec
#assert_statement Juris.from_trace
#assert_statement Juris.from_state
#assert_statement Juris.prefixes_ok
#assert_statement Juris.balance_spec
#assert_statement Juris.weekday_spec
#assert_statement Juris.defeat_spec
#assert_statement Juris.touch_spec
#assert_statement Juris.empty_spec
#assert_statement Juris.overlap_spec
#assert_statement Juris.fit_time
#assert_statement Juris.remove_time
#assert_statement Juris.eliminate_all
#assert_statement Juris.diff_spec
#assert_statement Juris.absent_spec
#assert_statement Juris.omitted_spec
#assert_statement Juris.lists_spec
#assert_statement Juris.ages_spec
#assert_statement Juris.limit_spec
#assert_statement Juris.floor_spec
#assert_statement Juris.out_spec
#assert_statement Juris.void_spec
#assert_statement Juris.year_spec
#assert_statement Juris.tally_spec
#assert_statement Juris.sum_spec
#assert_statement Juris.accrues_pow
#assert_statement Juris.product_spec
#assert_statement Juris.neither_spec
#assert_statement Juris.both_spec
#assert_statement Juris.chain
#assert_statement Juris.extend
#assert_statement Juris.bypass
#assert_statement Juris.conn_spec
#assert_statement Juris.reach_spec
#assert_statement Juris.cycle_spec
#assert_statement Juris.cut_spec
#assert_statement Juris.path_yes
#assert_statement Juris.loop_yes
#assert_statement Juris.loop_no
#assert_statement Juris.path_no
#assert_statement Juris.sum_negative
#assert_statement Juris.time_no
#assert_statement Juris.time_yes
#assert_statement nonunique_spec
#assert_statement fallsShort_spec
#assert_statement cycleCert_sound
#assert_statement endCert_sound
#assert_statement joint_spec
#assert_statement pair_cells_spec
#assert_statement same_spec
#assert_statement swallow_spec
#assert_implementation Numbering.flag against Numbering.deviation via Numbering.correct
#assert_implementation Bounds.flag against Bounds.deviation via Bounds.correct
#assert_implementation Calendar.flag against Calendar.deviation via Calendar.correct
#assert_implementation Week.flag against Week.deviation via Week.correct
#assert_dispatch evaluate "seq" against Numbering.packet via Numbering.sent
#assert_dispatch evaluate "band" against Bounds.packet via Bounds.sent
#assert_dispatch evaluate "cal" against Calendar.packet via Calendar.sent
#assert_dispatch evaluate "week" against Week.packet via Week.sent
#assert_statement Bridge.seq
#assert_statement Bridge.band
#assert_statement Bridge.bandDifference
#assert_statement Bridge.cal
#assert_statement Bridge.week
#assert_statement Extra.liftVote
#assert_statement Extra.three
#assert_statement Extra.four
#assert_statement Extra.six
#assert_statement Extra.seven
#assert_statement Extra.eight
#assert_statement Extra.nine
#assert_statement Extra.nineOrdered
#assert_statement Extra.ten
#assert_statement Extra.thirteen
#assert_statement Extra.fourteen
#assert_statement Extra.fifteen
#assert_statement Extra.parseFlatten
#assert_statement Extra.flattenParse
#assert_statement Extra.unique
#assert_statement Extra.twelve
#assert_statement Extra.positive
#assert_statement Extra.routeSound
#assert_statement Contract.one
#assert_statement Contract.two
#assert_statement Contract.five
#assert_statement Contract.eleven
#assert_statement Contract.all
#assert_statement Contract.rejected

example : ∀ (input : List Int) (b : Bool), vote input = some b ↔ Contract.packet input b := Contract.all
example : ∀ (input : List Int), vote input = none ↔ ¬∃ b, Contract.packet input b := Contract.rejected
#assert_live Juris.enum_complete via Hit.Juris_enum_complete
#assert_live Juris.covers via Hit.Juris_covers
#assert_live Juris.sat_spec via Hit.Juris_sat_spec
#assert_live Juris.fixed_local via Hit.Juris_fixed_local
#assert_live Juris.representative via Hit.Juris_representative
#assert_live Juris.fixed_spec via Hit.Juris_fixed_spec
#assert_live Juris.join_exact via Hit.Juris_join_exact
#assert_live Juris.robust_lead via Hit.Juris_robust_lead
#assert_live Juris.finite_readings via Hit.Juris_finite_readings
#assert_live Juris.missing_fact via Hit.Juris_missing_fact
#assert_live Juris.flat via Hit.Juris_flat
#assert_live Juris.return_exception via Hit.Juris_return_exception
#assert_live Juris.tie_criterion via Hit.Juris_tie_criterion
#assert_live Juris.duplicate_spec via Hit.Juris_duplicate_spec
#assert_live Juris.adjacent_spec via Hit.Juris_adjacent_spec
#assert_live Juris.jump_spec via Hit.Juris_jump_spec
#assert_live Juris.doubled_spec via Hit.Juris_doubled_spec
#assert_live Juris.omission_spec via Hit.Juris_omission_spec
#assert_live Juris.compare_spec via Hit.Juris_compare_spec
#assert_live Juris.calendar_spec via Hit.Juris_calendar_spec
#assert_live Juris.left_shift via Hit.Juris_left_shift
#assert_live Juris.gap_cuts via Hit.Juris_gap_cuts
#assert_live Juris.miss_spec via Hit.Juris_miss_spec
#assert_live Juris.gap_verified via Hit.Juris_gap_verified
#assert_live Juris.greatest_lower via Hit.Juris_greatest_lower
#assert_live Juris.helly1 via Hit.Juris_helly1
#assert_live Juris.not_halfplanes via Hit.Juris_not_halfplanes
#assert_live Juris.part_pair via Hit.Juris_part_pair
#assert_live Juris.component_core via Hit.Juris_component_core
#assert_live Juris.inconsistent_subset via Hit.Juris_inconsistent_subset
#assert_live Juris.path_sound via Hit.Juris_path_sound
#assert_live Juris.negative_cycle via Hit.Juris_negative_cycle
#assert_live Juris.complements via Hit.Juris_complements
#assert_live Juris.ring via Hit.Juris_ring
#assert_live Juris.anchor via Hit.Juris_anchor
#assert_live Juris.least_closed via Hit.Juris_least_closed
#assert_live Juris.rup_spec via Hit.Juris_rup_spec
#assert_live Juris.from_trace via Hit.Juris_from_trace
#assert_live Juris.from_state via Hit.Juris_from_state
#assert_live Juris.prefixes_ok via Hit.Juris_prefixes_ok
#assert_live Juris.balance_spec via Hit.Juris_balance_spec
#assert_live Juris.weekday_spec via Hit.Juris_weekday_spec
#assert_live Juris.defeat_spec via Hit.Juris_defeat_spec
#assert_live Juris.touch_spec via Hit.Juris_touch_spec
#assert_live Juris.empty_spec via Hit.Juris_empty_spec
#assert_live Juris.overlap_spec via Hit.Juris_overlap_spec
#assert_live Juris.fit_time via Hit.Juris_fit_time
#assert_live Juris.remove_time via Hit.Juris_remove_time
#assert_live Juris.eliminate_all via Hit.Juris_eliminate_all
#assert_live Juris.diff_spec via Hit.Juris_diff_spec
#assert_live Juris.absent_spec via Hit.Juris_absent_spec
#assert_live Juris.omitted_spec via Hit.Juris_omitted_spec
#assert_live Juris.lists_spec via Hit.Juris_lists_spec
#assert_live Juris.ages_spec via Hit.Juris_ages_spec
#assert_live Juris.limit_spec via Hit.Juris_limit_spec
#assert_live Juris.floor_spec via Hit.Juris_floor_spec
#assert_live Juris.out_spec via Hit.Juris_out_spec
#assert_live Juris.void_spec via Hit.Juris_void_spec
#assert_live Juris.year_spec via Hit.Juris_year_spec
#assert_live Juris.tally_spec via Hit.Juris_tally_spec
#assert_live Juris.sum_spec via Hit.Juris_sum_spec
#assert_live Juris.accrues_pow via Hit.Juris_accrues_pow
#assert_live Juris.product_spec via Hit.Juris_product_spec
#assert_live Juris.neither_spec via Hit.Juris_neither_spec
#assert_live Juris.both_spec via Hit.Juris_both_spec
#assert_live Juris.chain via Hit.Juris_chain
#assert_live Juris.extend via Hit.Juris_extend
#assert_live Juris.bypass via Hit.Juris_bypass
#assert_live Juris.conn_spec via Hit.Juris_conn_spec
#assert_live Juris.reach_spec via Hit.Juris_reach_spec
#assert_live Juris.cycle_spec via Hit.Juris_cycle_spec
#assert_live Juris.cut_spec via Hit.Juris_cut_spec
#assert_live Juris.path_yes via Hit.Juris_path_yes
#assert_live Juris.loop_yes via Hit.Juris_loop_yes
#assert_live Juris.loop_no via Hit.Juris_loop_no
#assert_live Juris.path_no via Hit.Juris_path_no
#assert_live Juris.sum_negative via Hit.Juris_sum_negative
#assert_live Juris.time_no via Hit.Juris_time_no
#assert_live Juris.time_yes via Hit.Juris_time_yes
#assert_live nonunique_spec via Hit.nonunique_spec
#assert_live fallsShort_spec via Hit.fallsShort_spec
#assert_live cycleCert_sound via Hit.cycleCert_sound
#assert_live endCert_sound via Hit.endCert_sound
#assert_live joint_spec via Hit.joint_spec
#assert_live pair_cells_spec via Hit.pair_cells_spec
#assert_live same_spec via Hit.same_spec
#assert_live swallow_spec via Hit.swallow_spec
#assert_live Bridge.seq via Hit.Bridge_seq
#assert_live Bridge.band via Hit.Bridge_band
#assert_live Bridge.bandDifference via Hit.Bridge_bandDifference
#assert_live Bridge.cal via Hit.Bridge_cal
#assert_live Bridge.week via Hit.Bridge_week
#assert_live Extra.liftVote via Hit.Extra_liftVote
#assert_live Extra.three via Hit.Extra_three
#assert_live Extra.four via Hit.Extra_four
#assert_live Extra.six via Hit.Extra_six
#assert_live Extra.seven via Hit.Extra_seven
#assert_live Extra.eight via Hit.Extra_eight
#assert_live Extra.nine via Hit.Extra_nine
#assert_live Extra.nineOrdered via Hit.Extra_nineOrdered
#assert_live Extra.ten via Hit.Extra_ten
#assert_live Extra.thirteen via Hit.Extra_thirteen
#assert_live Extra.fourteen via Hit.Extra_fourteen
#assert_live Extra.fifteen via Hit.Extra_fifteen
#assert_live Extra.parseFlatten via Hit.Extra_parseFlatten
#assert_live Extra.flattenParse via Hit.Extra_flattenParse
#assert_live Extra.unique via Hit.Extra_unique
#assert_live Extra.twelve via Hit.Extra_twelve
#assert_live Extra.positive via Hit.Extra_positive
#assert_live Extra.routeSound via Hit.Extra_routeSound
#assert_live Contract.one via Hit.Contract_one
#assert_live Contract.two via Hit.Contract_two
#assert_live Contract.five via Hit.Contract_five
#assert_live Contract.eleven via Hit.Contract_eleven
#assert_live Contract.all via Hit.Contract_all
#assert_live Contract.rejected via Hit.Contract_rejected
#assert_live Numbering.correct via Hit.Numbering_correct
#assert_live Bounds.correct via Hit.Bounds_correct
#assert_live Calendar.correct via Hit.Calendar_correct
#assert_live Week.correct via Hit.Week_correct
#assert_live Numbering.sent via Hit.Numbering_sent
#assert_live Bounds.sent via Hit.Bounds_sent
#assert_live Calendar.sent via Hit.Calendar_sent
#assert_live Week.sent via Hit.Week_sent
