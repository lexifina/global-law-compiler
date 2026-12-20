"""FLAG-10260: a summary and a directed replacement are not competing enactments."""
from importlib.util import find_spec
import unittest
import pytest


@unittest.skipUnless(find_spec("compiler.frontends.gazette") is not None, "requires gazette frontend")
class BoldReplacement(unittest.TestCase):
    def test_summary_does_not_collide_with_quoted_replacement(self):
        from compiler.frontends.gazette import adapter
        from glcv import keys

        unit = '2:us-fr-r3'
        row = dict(unit=unit, act='2014/1', path='2014/1.md', work='w:' + unit + '/2014/1',
                   expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
                   release='fixture')
        for label, direction in [('52.524', '8. Section 52.524 is revised to read as follows:'),
                                 ('52.931', '16. Section 52.931(d) is revised to read as follows:')]:
            with self.subTest(label=label):
                intro = f'# Title\n\n## Background\n\nNotes.\n\n## § {label} Scope\n\nSummary.\n\n'
                prefix = intro + 'PART 52--RULES\n\n' + direction + '\n\n'
                data = (prefix + f'**§ {label}**\n\n**Scope.**\n\n(d) Text.\n').encode()
                out = {}
                adapter.emit(out, row, data, keys, 'test')
                nodes = out['node']
                matches = [n for n in nodes if n['kind'] == 'quote'
                           and n['segments'][0][1] == len(prefix.encode())]
                self.assertEqual(len(matches), 1)
                quote, = matches
                self.assertFalse(quote.get('provision_key'))
                owner = quote['ext']['quoted_by']
                self.assertTrue(owner)
                self.assertEqual([data[a:b].strip() for n in nodes if n['kind'] == 'provision'
                                  and n['ext']['path'] == owner for _, a, b, *_ in n['segments']],
                                 [direction.encode()])
                self.assertFalse(any(n.get('ext', {}).get('identity_pending') == 'address_collision'
                                     for n in nodes))

    def _check(self, second):
        from compiler.frontends.gazette import adapter
        from glcv import keys

        unit = '2:us-fr-r3'
        row = dict(unit=unit, act='2000/1', path='2000/1.md', work='w:' + unit + '/2000/1',
                   expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
                   release='fixture')
        data = ('# Title\n\n## Background\n\nDiscussion.\n\n## § 141.11 Scope\n\nSummary.\n\n'
                '## § 142.11 Scope\n\nSummary.\n\n').encode()
        starts = {}
        for part, number in enumerate((2, second), 141):
            data += f'PART {part}--RULES\n\n'.encode()
            owner_start = len(data)
            data += (f'{number}. Section {part}.11 is amended by revising paragraph (d) '
                     'to read as follows:\n\n').encode()
            starts[len(data)] = owner_start
            data += f'**§ {part}.11**\n\n**Scope.**\n\n(d) Text.\n\n'.encode()
        out = {}
        adapter.emit(out, row, data, keys, 'test')
        quotes = [n for n in out['node'] if n['kind'] == 'quote']
        self.assertCountEqual([n['segments'][0][1] for n in quotes], list(starts))
        for quote in quotes:
            self.assertFalse(quote.get('provision_key'))
            owner = quote['ext']['quoted_by']
            self.assertEqual([n['segments'][0][1] for n in out['node']
                              if n['kind'] == 'provision' and n['ext']['path'] == owner],
                             [starts[quote['segments'][0][1]]])

    def test_control(self):
        self._check(3)

    @pytest.mark.xfail(reason="FLAG-10260", raises=AssertionError, strict=False)
    def test_numbered_directions_can_restart_in_a_new_part(self):
        self._check(2)
