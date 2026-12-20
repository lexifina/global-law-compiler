"""FLAG-20257: release evidence must survive a DOI resolver spelling."""
from tlogb_known import unchanged
import pytest
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts')
from compiler.frontends.courts import adapter


class ReleaseUrl(unittest.TestCase):
    doi = '10.5281/zenodo.10591110'

    def release(self, prefix):
        source = 'Court Dataset, ' + prefix + self.doi + ' ; ZIP SHA-256 ' + 'a' * 64
        return adapter.provenance({'source': source}).get('release')

    @pytest.mark.xfail(unchanged('frontends/courts'), raises=AssertionError, reason='FLAG-20257 on 75039bed')
    def test_resolver_equals_doi(self):
        expected = self.release('DOI: ')
        self.assertTrue(expected)
        self.assertEqual(expected, self.release('https://doi.org/'))

    def test_no_implied_receipt(self):
        for prefix in ('not https://doi.org/', 'https://doi.org.invalid/',
                       'https://example.invalid/https://doi.org/', 'https://doi.org/?x='):
            with self.subTest(prefix=prefix):
                self.assertIsNone(self.release(prefix))
