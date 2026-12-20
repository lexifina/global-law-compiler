import unittest

if __package__:
    from .parallel import candidate, slots
else:
    from parallel import candidate, slots


class Parallel(unittest.TestCase):
    def test_collection_profile(self):
        self.assertEqual(candidate('leg:2:us-sal-split/statutes-at-large/vol-001/pl-1-ix'),
                         candidate('w:2:us-sal/statutes-at-large/vol-001/pl-1-ix'))
        self.assertNotEqual(candidate('leg:2:j-split/a'), candidate('w:2:j/a'))
        self.assertNotEqual(candidate('w:2:x/acts/a-split'), candidate('w:x/acts/a'))

    def test_prefix_is_not_an_act(self):
        self.assertIsNone(candidate('w:2:uk'))
        self.assertIsNone(candidate('w:2:a/'))
        self.assertEqual(candidate('w:s:c/acts/2020/1'), candidate('w:c/acts/2020/1'))

    def test_two_addresses(self):
        self.assertEqual(slots([('one', 'c')], [('two', 'c')]), 'parallel')
        self.assertEqual(slots([('one', 'c')], [('one', 'd')]), 'changed')
        self.assertEqual(slots([], []), 'absent')
