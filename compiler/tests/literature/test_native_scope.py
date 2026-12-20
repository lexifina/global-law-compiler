"""Exchange controls: identifiers are scoped, mention capture need not validate."""
import re
import unittest
from collections import Counter


def resolution(paths, links, leaf=False):
    def key(x):
        return x.rsplit('/', 1)[-1] if leaf else x
    index = Counter(map(key, paths))
    return Counter(min(2, index[key(x)]) for x in links)


def ordinal_ok(candidate):
    parts = candidate.split(':')
    return len(parts) == 5 and bool(re.fullmatch('[A-Za-z0-9.]{1,25}', parts[-1]))


class NativeScope(unittest.TestCase):
    def test_uslm_path(self):
        ids = ['/us/a/1', '/us/b/1', '/us/b/2']
        refs = ['/us/a/1', '/us/c/2']
        self.assertEqual(resolution(ids, refs), {1: 1, 0: 1})
        self.assertEqual(resolution(ids, refs, True), {2: 1, 1: 1})

    def test_ecli_ordinal_only(self):
        prefix = 'ECLI:NL:HR:2020:'
        self.assertTrue(ordinal_ok(prefix + 'A.' + '1' * 23))
        for bad in ('A_B', 'A' * 26, '', 'A:B'):
            self.assertFalse(ordinal_ok(prefix + bad))
