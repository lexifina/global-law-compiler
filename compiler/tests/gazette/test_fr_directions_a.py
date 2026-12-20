"""B1.7 #3: in Federal Register text (not Markdown) a numbered direction at the end of a section's span that sets
out the next section ('11. Section 172.429 is revised to read as follows:' before 'Sec. 172.429') closes the open
section: the direction is its own provision ('amend:11' under its part) and the next section a quote it owns."""
import unittest

from compiler.frontends.gazette import adapter
from glcv import keys

UNIT = '2:us-fr-r1'
ROW = dict(unit=UNIT, act='1997/18995', path='1997/18995.txt', work='w:' + UNIT + '/1997/18995',
           expression='current', holding=UNIT, retrieved_from='file:/fixture/test.txt', release='fixture')
DIRECTION = '11. Section 172.429 is revised to read as follows:'
HEAD = ('Hazardous Materials\n\n[Federal Register Volume 62, Number 192 (Friday, October 3, 1997)]\n\n'
        'For the reasons set out in the preamble, 49 CFR part 172 is amended as follows:\n\n'
        'PART 172--HAZARDOUS MATERIALS TABLE\n\n'
        'Sec. 172.416  Placard.\n\n(a) Each placard shall be as shown.\n\n')


def emit(data):
    out = {}
    adapter.emit(out, ROW, data, keys, 'test')
    return out['node']


def text(data, n):
    return b' '.join(data[a:b].strip() for _, a, b, *_ in n['segments'])


class FrDirectionCloses(unittest.TestCase):
    def test_direction_closes_section_and_owns_next(self):
        data = (HEAD + '    ' + DIRECTION + '\n\nSec. 172.429  Poison placard.\n\n(a) Text of the placard.\n').encode()
        nodes = emit(data)
        prov = {tuple(n['ext']['path']): n for n in nodes if n['kind'] == 'provision'}
        self.assertIn(('sec:172.416',), prov)
        self.assertNotIn(b'is revised', text(data, prov[('sec:172.416',)]))
        self.assertIn(('part:172', 'amend:11'), prov)
        self.assertEqual(text(data, prov[('part:172', 'amend:11')]), DIRECTION.encode())
        q = [n for n in nodes if n['kind'] == 'quote' and b'Sec. 172.429' in text(data, n)]
        self.assertEqual(len(q), 1)
        self.assertEqual(q[0]['ext']['quoted_by'], ['part:172', 'amend:11'])
        self.assertNotIn(('sec:172.429',), prov)

    def test_plain_next_section_not_quoted(self):
        data = (HEAD + 'Sec. 172.429  Poison placard.\n\n(a) Text of the placard.\n').encode()
        nodes = emit(data)
        paths = [n['ext']['path'] for n in nodes if n['kind'] == 'provision']
        self.assertEqual(paths, [['sec:172.416'], ['sec:172.429']])
        self.assertFalse([n for n in nodes if n['kind'] == 'quote'])

    def test_direction_naming_other_section_does_not_close(self):
        data = (HEAD + '    11. Section 172.500 is revised to read as follows:\n\n'
                'Sec. 172.429  Poison placard.\n\n(a) Text.\n').encode()
        paths = [n['ext']['path'] for n in emit(data) if n['kind'] == 'provision']
        self.assertEqual(paths, [['sec:172.416'], ['sec:172.429']])


    def test_direction_after_stars_adding_a_part_is_its_own_provision(self):
        # B1.7 #24 (95-7491): '16. Title 40 is amended by adding part 74' at the end of quoted Sec. 73.52
        d16 = '    16. Title 40 is amended by adding part 74 to read as follows: '
        data = (HEAD + '    ' + DIRECTION + '\n\nSec. 172.429  Poison placard.\n\n(a) Text of the placard.\n'
                '* * * * *\n' + d16 + '\nPART 174--OPT-INS\n\nSec. 174.1  Purpose and scope.\n\n(a) Scope.\n'
                ).encode()
        nodes = emit(data)
        prov = {tuple(n['ext']['path']): n for n in nodes if n['kind'] == 'provision'}
        self.assertIn(('part:172', 'amend:16'), prov)
        self.assertEqual(text(data, prov[('part:172', 'amend:16')]), d16.strip().encode())
        q = [n for n in nodes if n['kind'] == 'quote' and b'Sec. 172.429' in text(data, n)]
        self.assertEqual(len(q), 1)
        self.assertNotIn(b'16. Title', text(data, q[0]))

    def test_direction_without_stars_stays(self):
        data = (HEAD + 'Sec. 172.429  Poison placard.\n\n(a) Text of the placard.\n'
                '    16. Title 40 is amended by adding part 74 to read as follows: \nPART 174--OPT-INS\n\n'
                'Sec. 174.1  Purpose and scope.\n\n(a) Scope.\n').encode()
        paths = [n['ext']['path'] for n in emit(data) if n['kind'] == 'provision']
        self.assertNotIn(['part:172', 'amend:16'], paths)


    def test_two_directions_after_part_line_are_two_provisions(self):
        # 95-7491: 'PART 73--...' then '12. The authority citation ...' / 'Authority: ...' / '13. Section 73.34 ...'
        data = (HEAD + '* * * * *\n\nPART 173--SHIPPERS\n\n    12. The authority citation for part 173 is revised to '
                'read as \nfollows:\n\n    Authority: 49 U.S.C. 5101-5127.\n\n    13. Section 173.34 is amended by '
                'revising paragraph (c) to read as follows:\n\n\nSec. 173.34  Recordation.\n\n(c) Text.\n').encode()
        nodes = emit(data)
        prov = {tuple(n['ext']['path']): n for n in nodes if n['kind'] == 'provision'}
        self.assertIn(('part:173', 'amend:12'), prov)
        self.assertNotIn(b'13. Section', text(data, prov[('part:173', 'amend:12')]))
        self.assertIn(b'Authority:', text(data, prov[('part:173', 'amend:12')]))
        self.assertIn(('part:173', 'amend:13'), prov)


if __name__ == '__main__':
    unittest.main()
