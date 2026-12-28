# proof-id: pf-a1860d86b346
"""Finland, employees pensions act (395/2006), section 87(2): the event it waits for is not in the section it cites. Superseded by z3535-8r.
Text: "kun perhe-eläkkeen perusteena olevaan työkyvyttömyyseläkkeeseen lisätään 84 §:n 3 momentin mukaisesti kertakorotus".
Section 84(3) says only that the reductions of sections 92 to 94 "ei oteta huomioon"; the lump increase of section 84(5) goes to the family pension
("maksussa olevaan perhe-eläkkeeseen lisätään kertakorotus") and that of section 81(1) to the disability pension.
Encoded: the acts of adding or leaving out that sections 81 and 84 prescribe, as a closed list. This is a look-up in that list, not a proof
about pensions in time; z3535-8r proves the same result for every course of events.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import z3 as z
from claim import check, control, done

section, sub, act, target = z.Ints('section sub act target')
basis, disability, family = range(3); earned, assumed, left_out, accrued, increase = range(5)
rows = [(84, 1, earned, basis), (84, 2, assumed, basis), (84, 3, left_out, basis), (84, 4, accrued, basis), (84, 5, increase, family), (81, 1, increase, disability)]
listed = lambda rs: z.Or(*[z.And(section == a, sub == b, act == c, target == d) for a, b, c, d in rs])
event = [act == increase, target == disability]; cited = [section == 84, sub == 3]
check('section 84(3) adds an increase to the disability pension', 'unsat', listed(rows), cited, event)
check('it adds no increase to anything', 'unsat', listed(rows), cited, act == increase)
check('no part of section 84 adds one to the disability pension', 'unsat', listed(rows), section == 84, event)
check('section 81(1) does', 'sat', listed(rows), section == 81, event)
control('with a row for such an increase in section 84(3), the event exists', 'sat', listed(rows + [(84, 3, increase, disability)]), cited, event)
control('section 84(5) does add an increase, to the family pension', 'sat', listed(rows), section == 84, act == increase, target == family)
done()
