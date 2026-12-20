import CheckIO
import Bridge
import FactsTheorems
#assert_spec_module Sequence
#assert_spec_module Cells
#assert_spec_module Civil
#assert_spec_module Numbering
#assert_spec_module Bounds
#assert_spec_module Calendar
#assert_spec_module Week
#assert_spec_module Page
#assert_spec_module Main
#assert_spec_module Packets
#assert_implementation Numbering.flag against Numbering.deviation via Numbering.correct
#assert_implementation Bounds.flag against Bounds.deviation via Bounds.correct
#assert_implementation Calendar.flag against Calendar.deviation via Calendar.correct
#assert_implementation Week.flag against Week.deviation via Week.correct
#assert_dispatch evaluate "seq" against Numbering.packet via Numbering.sent
#assert_dispatch evaluate "band" against Bounds.packet via Bounds.sent
#assert_dispatch evaluate "cal" against Calendar.packet via Calendar.sent
#assert_dispatch evaluate "week" against Week.packet via Week.sent
#assert_spec_module Facts
#assert_statement Facts.sent
#assert_statement Facts.allSent
#assert_shell Bridge entry Bridge.entry uses Bridge.present and Facts.ask
#assert_shell Bridge entry Bridge.entry uses Bridge.present and Facts.run
#print axioms Facts.sent
#print axioms Facts.allSent
