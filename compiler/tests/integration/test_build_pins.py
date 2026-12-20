"""Do not let top-level commit grouping hide a mixed generation."""
import unittest

from build_pins import observed_build


class TestBuildPins(unittest.TestCase):
    def test_alternative_shapes(self):
        a, b = '1' * 7, '2' * 7
        for record in ({'pins': {'build_commit': a, 'upstream': b}},
                       {'pins': {'commit': a, 'engine': b}},
                       {'run_record': {'commit': a}}, {'commit': a}):
            self.assertEqual(observed_build(record), ('short', a))
        self.assertEqual(observed_build({'commit': 'a' * 40}), ('full', 'a' * 40))

    def test_no_inference(self):
        for record in ({'commit': 'draft'}, {'pin': '1' * 40},
                       {'pins': {'upstream': '2' * 40}}, {'run_record': 'm'}):
            self.assertEqual(observed_build(record), ('unknown', ''))

    def test_heterogeneous_not_last_writer(self):
        a, b = 'a' * 40, 'b' * 40
        builds = [{'pins': {'commit': b}}, {'commit': a}]
        for order in (builds, reversed(builds)):
            self.assertEqual({observed_build(m) for m in order},
                             {('full', a), ('full', b)})
