# proof-id: pf-f03b357ddc84
"""United States, 38 C.F.R. section 3.2500(c): the options after each decision on a veteran's claim form a circle.
Text: after an initial or supplemental claim: supplemental claim, higher-level review or appeal to the Board; after higher-level review: supplemental claim or
appeal to the Board; after a Board decision: supplemental claim (or the court).
Encoded: an arrow per option, and a number for each kind of decision that would have to fall along every arrow. Assumed: only these options, no court appeal.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

I, S, H, B = Ints('initial supplemental higher board'); options = {'IS': I > S, 'IH': I > H, 'IB': I > B, 'SH': S > H, 'SB': S > B, 'HS': H > S, 'HB': H > B, 'BS': B > S}
check('no order of the four kinds of decision only moves forward', 'unsat', *options.values())
check('Board and supplemental claim alone already form a circle', 'unsat', options['SB'], options['BS'])
check('higher-level review and supplemental claim form another', 'unsat', options['SH'], options['HS'])
control('without the supplemental claim after a Board decision or a review the options come to an end', 'sat', *[v for k, v in options.items() if k not in ('BS', 'HS')])
control('cutting only one of them does not end it', 'unsat', *[v for k, v in options.items() if k != 'BS'])
done()
