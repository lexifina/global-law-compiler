"""FLAG-20198: a standalone case citation is not a signature."""
import unittest


class ClosingBlocks(unittest.TestCase):
    def test_citation_after_closing(self):
        from compiler.frontends.p6courts.adapter import layout
        closing = 'Dit arrest is gewezen door de Hoge Raad.'
        cite = 'ECLI:NL:GHSHE:2020:42'
        raw = '<uitspraak><para>' + ('Motivering. ' * 24) + '</para>'
        raw += f'<para>{closing}</para><para>{cite}</para></uitspraak>'
        data, _, _, units, groups, _ = layout('nl-hr', raw.encode(), 'application/xml')
        labels = {data[units[i][0]:units[i][1]].decode(): kind
                  for _, leaves in groups for i, kind in leaves}
        self.assertEqual(labels[closing], 'signature')
        self.assertNotEqual(labels[cite], 'signature')
