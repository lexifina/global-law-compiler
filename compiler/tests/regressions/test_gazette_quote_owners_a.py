"""FLAG-10254: a section start alone does not establish who enacted it."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec("compiler.frontends.gazette") is not None, "requires gazette frontend")
class QuotedSections(unittest.TestCase):
    def test_replacement_is_linked_to_direction(self):
        from compiler.frontends.gazette import adapter
        from glcv import keys

        unit = '2:us-fr-r1'
        row = dict(unit=unit, act='1998/1', path='1998/1.md', work='w:' + unit + '/1998/1',
                   expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
                   release='fixture')
        for headings in (2, 0):
            with self.subTest(headings=headings):
                text = '# Record\n\n' + '## Background\n\nSome text.\n\n' * headings
                text += 'PART 260--GUIDES\n\n'
                expected = []
                for i, sec in enumerate((2, 5), 1):
                    direction = f'{i}. Section 260.{sec} is revised to read as follows:'
                    body = f'Sec. 260.{sec}  Scope.\n\n    (a) Text.'
                    expected.append((direction, body))
                    text += f'    {direction}\n\n{body}\n\n'
                text += '[FR Doc. 00-1 Filed]\n'
                out = {}
                data = text.encode()
                adapter.emit(out, row, data, keys, 'test')
                spans = [(n, data[s:e].decode()) for n in out['node'] for _, s, e, *_ in n['segments']]
                quotes = [(n, b) for n, b in spans if n['kind'] == 'quote']
                self.assertEqual([b for n, b in quotes], [b for _, b in expected])
                for (q, _), (direction, _) in zip(quotes, expected):
                    self.assertFalse(q.get('provision_key'))
                    owner = q['ext']['quoted_by']
                    self.assertTrue(owner)
                    self.assertEqual([b for n, b in spans if n['kind'] == 'provision'
                                      and n['ext'].get('path') == owner], [direction])
