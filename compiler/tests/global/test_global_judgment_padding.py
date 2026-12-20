"""A trailing space before an interior decision marker cannot change its role."""
import unittest

from test_global_adjacent_quotes import CASES
from test_global_boundary_context import high
from test_global_quote_extent import absorb
from tlg_expected import known


def scores(tail):
    results = {}
    for name, marker in CASES.items():
        lead = marker + '\nThe rule applies.\nAs stated.'
        for offset in (59, 60):
            prefix = lead + ' ' * (offset - len(lead.encode()) - 2) + '\n\n'
            if len(prefix.encode()) != offset:
                raise ValueError(name)
            results[name, offset] = 'judgment' in high('provision', prefix + tail)
    return results


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class InteriorRole(unittest.TestCase):
    @known('FLAG-40272')
    def test_heading(self):
        hits = scores('BESLISSING')
        self.assertEqual(sum(hits.values()), 2 * len(CASES))

    @known('FLAG-10323')
    def test_running_prose(self):
        hits = scores('De beslissingen van de overheid zijn openbaar.')
        self.assertEqual(sum(hits.values()), 0)
