"""FLAG-10237: chunk ordinal is not a stable legal address."""
import unittest
from types import SimpleNamespace
from unittest.mock import patch


class CountedGap(unittest.TestCase):
    def test_positional_gap_pending(self):
        try:
            from compiler.frontends.gazette import adapter as a
        except ModuleNotFoundError as exc:
            if exc.name in ("compiler.frontends", "compiler.frontends.gazette",
                            "pyarrow", "pyarrow.parquet"):
                self.skipTest(str(exc))
            raise
        lines = ['Article 1. Test.', 'Words without heading.', '# Part II', 'Article 2. Test.']
        data = '\n'.join(lines).encode()
        chunks = [dict(a=0, b=1, path=['art:1'], context=[]),
                  dict(a=3, b=4, path=['art:2'], context=['part:2'])]
        rec = dict(work='w:test', expression='current', unit='u', act='a', path='f')
        keys = SimpleNamespace(tree_id=lambda *x: 't', node_key=lambda tid, p: str(p))
        out = {}
        with patch.object(a, 'acquisition_rows', return_value=('h', 'aid', data, 'hash')), \
             patch.object(a, 'layout', return_value=(lines, None, [], chunks, False)):
            a.emit_rows(out, rec, data, keys, 'r')
        provisions = [n for n in out['node'] if n['kind'] == 'provision']
        self.assertTrue(provisions[0].get('provision_key'))
        gap, = [n for n in provisions if n['ext'].get('boundary') == 'unmarked']
        self.assertFalse(gap.get('provision_key'))
        self.assertTrue(gap['ext'].get('identity_pending'))


if __name__ == '__main__':
    unittest.main()
