"""Gazette container metadata does not make judicial holdings recitals."""
import unittest
import importlib.util


class Keys:
    @staticmethod
    def tree_id(*args):
        return 't:' + 'a' * 64

    @staticmethod
    def node_key(tree, path):
        return 'n:' + '.'.join(map(str, path))


class Gazette(unittest.TestCase):
    def parse(self, slug, text):
        if not importlib.util.find_spec('compiler.frontends') or not importlib.util.find_spec('compiler.frontends.pl_prov'):
            self.skipTest('P4 adapter required')
        from compiler.frontends.pl_prov.adapter import emit
        out = {}
        emit(out, slug + '/2024/1/preambula.md', text.encode(), Keys, 'test', 'x:test')
        return out

    def test_preamble(self):
        rows = self.parse('ustawa', 'Mając na uwadze dobro wspólne,')
        self.assertFalse(rows.get('effect'))
        self.assertIn('preamble', {n['kind'] for n in rows['node']})

    def test_judgment(self):
        rows = self.parse('orzeczenie', 'Trybunał Konstytucyjny\n\norzeka:\n\nI\n\n'
                          'Art. 1 jest niezgodny z Konstytucją.\n\nII\n\n'
                          'Przepis wymieniony w części I wyroku traci moc obowiązującą '
                          'z upływem 6 miesięcy od dnia ogłoszenia wyroku.')
        kinds = {n['node_key']: n['kind'] for n in rows['node']}
        self.assertFalse(any(kinds[e['acting_node']] == 'recital' for e in rows.get('effect', [])))
        self.assertTrue('decision' in kinds.values() or 'operative_part' in kinds.values() or
                        'unparsed' in kinds.values() or any(n.get('quality') not in (None, 'ok') for n in rows['node']),
                        'route a judgment to decision handling or mark unresolved')
