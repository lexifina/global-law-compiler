"""S7: RFC 3986 §§5.2.4, 6.2.2.3. Preserve evidence; do not bind a discarded prefix."""
import unittest

import pytest
from compiler.ids import keys
from compiler.frontends.clml import adapter


class PathTarget(unittest.TestCase):
    def link(self, suffix):
        uri = 'https://www.legislation.gov.uk/id/ukpga/2024/2' + suffix
        xml = ('<Legislation><P1><Pnumber>1</Pnumber><Text>'
               f'<Citation URI="{uri}">the Act</Citation>'
               '</Text></P1></Legislation>').encode()
        rec = dict(id='ukla/2025/1', version='enacted', holding='test', path='1.xml',
                   original_url='test', retrieved_at='2026-01-01T00:00:00Z')
        out = {}
        adapter.emit(out, rec, xml, {'ukpga/2024/2', 'ukpga/2024/3'}, keys, 'test')
        row, = out['reference']
        self.assertEqual(row['uri'], uri)
        text, a, b = row['span']
        self.assertEqual(out['_blobs'][text][a:b], b'the Act')
        return row

    def test_kept_prefix(self):
        for tail in ('/section/4', '/section/4?x=/../3', '#/../3', '/section/4.2'):
            with self.subTest(tail=tail):
                row = self.link(tail)
                self.assertEqual(row['resolution'], 'resolved')
                self.assertEqual(row['target_instrument'], adapter.work_of('ukpga/2024/2'))

    # FLAG-30111 reconciled 2026-12-16: fixed in clml 189a34c9 (RFC 3986 s.5.2.4 dot-segment removal); regression guard
    def test_discarded_prefix(self):
        # One assertion, not subTest: pytest reports a non-strict xfail parent as XPASS
        # when only its subtests fail (EXP-30230).
        wrong = []
        for tail in ('/../3', '/section/../../3/section/4', '/./../3'):
            row = self.link(tail)
            if row['resolution'] == 'resolved':
                ok = row['target_instrument'] == adapter.work_of('ukpga/2024/3')
            else:
                ok = row.get('target_instrument') is None
            if not ok:
                wrong.append((tail, row.get('target_instrument')))
        self.assertEqual(wrong, [])
