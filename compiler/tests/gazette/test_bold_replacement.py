"""FLAG-10260: a Markdown summary ('## § 52.524 Scope') and the bold replacement its numbered direction sets out
('8. Section 52.524 is revised to read as follows:' then '**§ 52.524**') do not share one address: the summary is
preamble, the direction a provision ('amend:8') and the replacement a quote it owns."""
import unittest

from compiler.frontends.gazette import adapter
from glcv import keys

UNIT = '2:us-fr-r3'
ROW = dict(unit=UNIT, act='2014/1', path='2014/1.md', work='w:' + UNIT + '/2014/1', expression='current',
           holding=UNIT, retrieved_from='file:/fixture/test.md', release='fixture')


def emit(data):
    out = {}
    adapter.emit(out, ROW, data, keys, 'test')
    return out['node']


class BoldReplacementQuote(unittest.TestCase):
    def check(self, prefix, data, direction):
        nodes = emit(data)
        q = [n for n in nodes if n['kind'] == 'quote' and n['segments'][0][1] == len(prefix.encode())]
        self.assertEqual(len(q), 1)
        self.assertFalse(q[0].get('provision_key'))
        owner = q[0]['ext']['quoted_by']
        self.assertEqual([data[a:b].strip() for n in nodes if n['kind'] == 'provision' and n['ext']['path'] == owner
                          for _, a, b, *_ in n['segments']], [direction.encode()])
        self.assertFalse([n for n in nodes if n.get('ext', {}).get('identity_pending') == 'address_collision'])
        return nodes

    def test_revised_section(self):
        for label, direction in [('52.524', '8. Section 52.524 is revised to read as follows:'),
                                 ('52.931', '16. Section 52.931(d) is revised to read as follows:')]:
            with self.subTest(label=label):
                prefix = (f'# Title\n\n## Background\n\nNotes.\n\n## § {label} Scope\n\nSummary.\n\n'
                          f'PART 52--RULES\n\n{direction}\n\n')
                self.check(prefix, (prefix + f'**§ {label}**\n\n**Scope.**\n\n(d) Text.\n').encode(), direction)

    def test_amend_direction_and_reserved_section(self):
        # 'Amend § 205.603 by ... to read as follows:' sets out the section; a '[Amended]' section with no
        # direction before it stays a provision of its own (one address, no collision)
        direction = '2. Amend § 205.603 by adding new paragraph (b)(2) to read as follows:'
        prefix = ('# Title\n\n## Background\n\n## § 205.603 Synthetic\n\nSummary.\n\n## § 205.605 Other\n\n'
                  'Summary.\n\n## List of Subjects in 7 CFR Part 205\n\nOrganic.\n\n## PART 205—PROGRAM\n\n'
                  '1. The authority citation for 7 CFR part 205 continues to read as follows:\n\n'
                  f'## Authority:\n\n7 U.S.C. 6501.\n\n{direction}\n\n')
        data = (prefix + '**§ 205.603**\n\n**Synthetic.**\n\n(b) * * *\n\n(2) Sulfur.\n\n'
                '**§ 205.605**\n\n**[Amended]**\n\n3. Amend § 205.605(b) by removing “X.”\n').encode()
        nodes = self.check(prefix, data, direction)
        own = [n for n in nodes if n['kind'] == 'provision' and n['ext']['path'] == ['par:205.605']]
        self.assertEqual(len(own), 1)
        self.assertTrue(own[0].get('provision_key'))
        self.assertFalse([n for n in nodes if n['kind'] == 'provision' and n['ext']['path'] == ['par:205.603']])

    def test_without_direction_unchanged(self):
        # bold sections that no numbered direction sets out keep their own addresses
        data = ('# Title\n\n## Background\n\nNotes.\n\n## Rule text\n\nPART 52--RULES\n\n**§ 52.1**\n\n**A.**\n\n'
                'Text.\n\n**§ 52.2**\n\n**B.**\n\nText.\n').encode()
        nodes = emit(data)
        self.assertFalse([n for n in nodes if n['kind'] == 'quote'])
        self.assertEqual(sorted(n['ext']['path'] for n in nodes if n['kind'] == 'provision'),
                         [['par:52.1'], ['par:52.2']])
