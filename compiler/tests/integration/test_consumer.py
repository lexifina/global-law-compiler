"""Check recursive downstream projections, not internal nodes or binding logs."""
import unittest

if __package__:
    from .consumer import leaks
else:
    from consumer import leaks


class Consumer(unittest.TestCase):
    def test_hidden_paths(self):
        n = 'n:' + '5a' * 32
        record = {'sources': [{'proof': '(' + n + ')'}, {n: None}],
                  'metadata': {'occurrence_key': None}}
        self.assertEqual(sorted(leaks(record)),
                         ['$.metadata.occurrence_key', '$.sources[0].proof',
                          '$.sources[1].<key>'])

    def test_clean_pair(self):
        record = {'key': ['p:000044w24', 'e:' + '5a' * 32],
                  'digest': '5a' * 32, 'fragment': 'n:short',
                  'annotation': 'section:' + '5a' * 32}
        self.assertEqual(list(leaks(record)), [])
